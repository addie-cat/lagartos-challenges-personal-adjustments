using System.Collections.Generic;
using DiskCardGame;
using InscryptionAPI.Ascension;
using InscryptionAPI.Helpers;
using System;
using System.Linq;
using InscryptionAPI.Card;
using UnityEngine;
using HarmonyLib;

namespace LagartosChallenges
{
    /// <summary>
    /// Game-side view of <see cref="ChallengeCatalog"/>: registers each challenge with InscryptionAPI and answers
    /// "is this challenge on in the current run?".
    /// </summary>
    internal static class Challenges
    {
        /// <summary>Ids the API assigned, by key.</summary>
        private static readonly Dictionary<ChallengeKey, AscensionChallenge> ids = new Dictionary<ChallengeKey, AscensionChallenge>();

        private static Texture2D positiveActivatedTexture;
        private static Texture2D negativeActivatedTexture;

        /// <summary>IDs assigned to dynamically registered custom-tribe challenges.</summary>
        private static readonly Dictionary<Tribe, AscensionChallenge> customTribeIds =
            new Dictionary<Tribe, AscensionChallenge>();

        /// <summary>Custom tribes permitted in face-down tribe choices.</summary>
        private static readonly HashSet<Tribe> customTribeChoices = new HashSet<Tribe>();

        private static readonly HashSet<string> generatedCustomTribeIconFiles =
            new HashSet<string>(StringComparer.OrdinalIgnoreCase)
            {
                "aquatic_only_icon.png",
                "arachnid_only_icon.png",
                "crustacean_only_icon.png",
                "feline_only_icon.png",
                "rodent_only_icon.png",
                "undead_only_icon.png"
            };

        private static readonly HashSet<ChallengeKey> tribeChallengeKeys =
            new HashSet<ChallengeKey>
        {
            ChallengeKey.CanineOnly,
            ChallengeKey.AvianOnly,
            ChallengeKey.InsectOnly,
            ChallengeKey.ReptileOnly,
            ChallengeKey.HoovedOnly,
            ChallengeKey.NoTribeOnly
        };

        /// <summary>Custom tribes whose challenges are active in the current run.</summary>
        internal static IReadOnlyCollection<Tribe> ActiveCustomTribes =>
            customTribeIds
                .Where(entry => Plugin.ChallengeActive(entry.Value))
                .Select(entry => entry.Key)
                .ToList();

        /// <summary>Active custom tribes permitted in face-down tribe choices.</summary>
        internal static IReadOnlyCollection<Tribe> ActiveCustomTribeChoices =>
            customTribeIds
                .Where(entry =>
                    customTribeChoices.Contains(entry.Key) &&
                    Plugin.ChallengeActive(entry.Value))
                .Select(entry => entry.Key)
                .ToList();

        /// <summary>
        /// Registers every catalog entry with InscryptionAPI, in catalog order.
        /// </summary>
        /// <param name="pluginGuid">Owner plugin GUID (part of each challenge id).</param>
        internal static void RegisterAll(string pluginGuid)
        {
            positiveActivatedTexture = TextureHelper.GetImageAsTexture(
                "challenge_eyeshine.png",
                typeof(Plugin).Assembly);

            negativeActivatedTexture = TextureHelper.GetImageAsTexture(
                "antichallenge_eyeshine.png",
                typeof(Plugin).Assembly);

            foreach (ChallengeDef def in ChallengeCatalog.All)
            {
                var registered = ChallengeManager.Add(
                    pluginGuid,
                    def.Title,
                    def.Description,
                    def.Points,
                    TextureHelper.GetImageAsTexture(def.IconFile, typeof(Plugin).Assembly),
                    def.Points < 0 ? negativeActivatedTexture : positiveActivatedTexture
);

                AscensionChallenge challengeId = registered.Challenge.challengeType;
                ids[def.Key] = challengeId;

                if (tribeChallengeKeys.Contains(def.Key))
                {
                    registered.SetIncompatibleChallengeGetter(
                        _ => GetOtherTribeChallengeIds(challengeId));
                }
            }
        }

        /// <summary>
        /// Discovers registered custom tribes and creates a tribe-only challenge for each tribe
        /// that currently has registered cards.
        /// </summary>
        /// <param name="pluginGuid">Owner plugin GUID.</param>
        internal static void RegisterCustomTribeChallenges(string pluginGuid)
        {
            var allCards = ScriptableObjectLoader<CardInfo>.AllData;

            var usedTitles = new HashSet<string>(
                ChallengeCatalog.All.Select(def => def.Title),
                StringComparer.OrdinalIgnoreCase);

            int registeredCount = 0;

            foreach (var tribeInfo in TribeManager.NewTribes
                .OrderBy(info => info.name, StringComparer.OrdinalIgnoreCase)
                .ThenBy(info => (int)info.tribe))
            {
                int memberCount = allCards.Count(card =>
                    card != null &&
                    card.tribes != null &&
                    card.tribes.Contains(tribeInfo.tribe));

                if (memberCount == 0)
                {
                    Plugin.Log.LogInfo(
                        $"Skipping custom tribe '{tribeInfo.name}': no registered cards.");
                    continue;
                }

                if (customTribeIds.ContainsKey(tribeInfo.tribe))
                {
                    Plugin.Log.LogWarning(
                        $"Custom tribe challenge already registered for '{tribeInfo.name}' " +
                        $"({tribeInfo.tribe}). Skipping duplicate.");
                    continue;
                }

                string displayName = FormatTribeName(tribeInfo.name);
                string title = $"{displayName} Only";

                // Avoid collisions with existing challenges or other custom tribe names.
                if (!usedTitles.Add(title))
                {
                    title = $"{displayName} ({tribeInfo.guid}, {(int)tribeInfo.tribe}) Only";

                    if (!usedTitles.Add(title))
                    {
                        Plugin.Log.LogWarning(
                            $"Could not generate a unique challenge title for '{tribeInfo.name}'.");
                        continue;
                    }
                }

                string description =
                    $"Only cards belonging to the {displayName} tribe may be offered.";

                // Larger card pools are somewhat less restrictive.
                int points = memberCount >= 80 ? 10 : 15;

                string iconFile = $"{displayName.ToLowerInvariant()}_only_icon.png";

                var icon = generatedCustomTribeIconFiles.Contains(iconFile)
                    ? TextureHelper.GetImageAsTexture(iconFile, typeof(Plugin).Assembly)
                    : tribeInfo.icon?.texture;

                if (icon == null)
                {
                    Plugin.Log.LogWarning(
                        $"Cannot register '{tribeInfo.name}' challenge: no icon is available.");
                    continue;
                }

                var challenge = ChallengeManager.Add(
                    pluginGuid,
                    title,
                    description,
                    points,
                    icon,
                    positiveActivatedTexture
                );

                customTribeIds.Add(
                    tribeInfo.tribe,
                    challenge.Challenge.challengeType);

                AscensionChallenge challengeId = challenge.Challenge.challengeType;

                challenge.SetIncompatibleChallengeGetter(
                    _ => GetOtherTribeChallengeIds(challengeId));

                if (tribeInfo.tribeChoice)
                {
                    customTribeChoices.Add(tribeInfo.tribe);
                }

                registeredCount++;

                Plugin.Log.LogInfo(
                    $"Registered custom tribe challenge '{title}': " +
                    $"cards={memberCount}, points={points}, " +
                    $"tribeChoice={tribeInfo.tribeChoice}.");
            }

            Plugin.Log.LogInfo(
                $"Registered {registeredCount} custom tribe challenge(s).");
        }

        internal static void InitializeOrdering()
        {
            ChallengeManager.ModifyChallenges -= OrderOurChallenges;
            ChallengeManager.ModifyChallenges += OrderOurChallenges;
        }

        private static List<ChallengeManager.FullChallenge> OrderOurChallenges(
            List<ChallengeManager.FullChallenge> challenges)
        {
            if (challenges == null)
                return challenges;

            var ourIds = new HashSet<AscensionChallenge>(
                ids.Values.Concat(customTribeIds.Values));

            var ours = challenges
                .Where(c =>
                    c?.Challenge != null &&
                    ourIds.Contains(c.Challenge.challengeType))
                .ToList();

            if (ours.Count == 0)
                return challenges;

            // Turn restrictions.
            var turnIds = new HashSet<AscensionChallenge>
    {
        ids[ChallengeKey.NoFirstTurnKill],
        ids[ChallengeKey.NoPhaseTurnKill]
    };

            // Tribe restrictions: vanilla tribes followed by custom tribes.
            var tribeIds = new HashSet<AscensionChallenge>
    {
        ids[ChallengeKey.CanineOnly],
        ids[ChallengeKey.AvianOnly],
        ids[ChallengeKey.InsectOnly],
        ids[ChallengeKey.ReptileOnly],
        ids[ChallengeKey.HoovedOnly],
        ids[ChallengeKey.NoTribeOnly]
    };

            tribeIds.UnionWith(customTribeIds.Values);

            // Event restrictions.
            var eventIds = new HashSet<AscensionChallenge>
    {
        ids[ChallengeKey.NoBoneAltar],
        ids[ChallengeKey.NoMysteriousStones],
        ids[ChallengeKey.NoMycologists],
        ids[ChallengeKey.NoDeckTrial],
        ids[ChallengeKey.NoConsumables],
        ids[ChallengeKey.NoCampfire],
        ids[ChallengeKey.NoBuyPelts],
        ids[ChallengeKey.NoTradePelts]
    };

            // Antichallenges.
            var antichallengeIds = new HashSet<AscensionChallenge>
    {
        ids[ChallengeKey.WorthySquirrel]
    };

            var categorizedIds = new HashSet<AscensionChallenge>(turnIds);
            categorizedIds.UnionWith(tribeIds);
            categorizedIds.UnionWith(eventIds);
            categorizedIds.UnionWith(antichallengeIds);

            var orderedOurs = ours
                .Where(c => turnIds.Contains(c.Challenge.challengeType))
                .Concat(ours.Where(c => tribeIds.Contains(c.Challenge.challengeType)))
                .Concat(ours.Where(c => eventIds.Contains(c.Challenge.challengeType)))

                // Preserve any future challenges that haven't been assigned a category.
                .Concat(ours.Where(c =>
                    !categorizedIds.Contains(c.Challenge.challengeType)))

                .Concat(ours.Where(c =>
                    antichallengeIds.Contains(c.Challenge.challengeType)))
                .ToList();

            var others = challenges
                .Where(c =>
                    c?.Challenge == null ||
                    !ourIds.Contains(c.Challenge.challengeType))
                .ToList();

            challenges.Clear();
            challenges.AddRange(others);
            challenges.AddRange(orderedOurs);

            Plugin.Log.LogInfo(
                $"[ChallengeOrdering] Grouped our challenges: " +
                $"turns={turnIds.Count}, tribes={tribeIds.Count}, " +
                $"events={eventIds.Count}, antichallenges={antichallengeIds.Count}.");

            return challenges;
        }

        internal static Dictionary<ChallengeManager.FullChallenge, int>
    ApplyTemporarySortLevels()
        {
            // Ensure our ordering callback has run before assigning sort keys.
            ChallengeManager.SyncChallengeList();

            var ourIds = new HashSet<AscensionChallenge>(
                ids.Values.Concat(customTribeIds.Values));

            var originalLevels =
                new Dictionary<ChallengeManager.FullChallenge, int>();

            int sortIndex = 0;

            foreach (var challenge in ChallengeManager.AllChallenges)
            {
                if (challenge?.Challenge == null ||
                    !ourIds.Contains(challenge.Challenge.challengeType))
                {
                    continue;
                }

                originalLevels.Add(challenge, challenge.UnlockLevel);

                // The paginator consumes its sorted list from the end.
                challenge.UnlockLevel = 10000 + sortIndex++;
            }

            return originalLevels;
        }

        internal static void RestoreTemporarySortLevels(
            Dictionary<ChallengeManager.FullChallenge, int> originalLevels)
        {
            if (originalLevels == null)
                return;

            foreach (var entry in originalLevels)
                entry.Key.UnlockLevel = entry.Value;
        }

        private static IEnumerable<AscensionChallenge> GetOtherTribeChallengeIds(
            AscensionChallenge current)
        {
            return ids
                .Where(entry => tribeChallengeKeys.Contains(entry.Key))
                .Select(entry => entry.Value)
                .Concat(customTribeIds.Values)
                .Where(id => id != current)
                .Distinct()
                .ToList();
        }

        /// <summary>Capitalizes the first character of a tribe name for display.</summary>
        private static string FormatTribeName(string name)
        {
            if (string.IsNullOrWhiteSpace(name))
                return "Unknown";

            name = name.Trim();
            return char.ToUpperInvariant(name[0]) + name.Substring(1);
        }

        /// <summary>The id the API assigned to a challenge.</summary>
        /// <param name="key">Challenge key.</param>
        /// <returns>Its <see cref="AscensionChallenge"/> value.</returns>
        internal static AscensionChallenge Id(ChallengeKey key) => ids[key];

        /// <summary>
        /// True when the current run is a Kaycee's Mod run with the challenge selected.
        /// </summary>
        /// <param name="key">Challenge key.</param>
        /// <returns>Whether it is on.</returns>
        internal static bool IsActive(ChallengeKey key) => ids.ContainsKey(key) && Plugin.ChallengeActive(ids[key]);

        /// <summary>Flashes the challenge's icon at the top left, like vanilla challenges do when they act.</summary>
        /// <param name="key">Challenge key.</param>
        internal static void ShowActivation(ChallengeKey key)
        {
            if (ids.ContainsKey(key)) ChallengeActivationUI.TryShowActivation(ids[key]);
        }

        /// <summary>Flashes the icons of active custom tribe challenges.</summary>
        internal static void ShowCustomTribeActivations()
        {
            foreach (var entry in customTribeIds)
            {
                if (Plugin.ChallengeActive(entry.Value))
                {
                    ChallengeActivationUI.TryShowActivation(entry.Value);
                }
            }
        }
    }

    [HarmonyPatch(typeof(AscensionChallengePaginator), "OnEnable")]
    internal static class ChallengeOrderingSortPatch
    {
        [HarmonyPrefix]
        private static void Prefix(
            out Dictionary<ChallengeManager.FullChallenge, int> __state)
        {
            __state = Challenges.ApplyTemporarySortLevels();
        }

        [HarmonyPostfix]
        private static void Postfix(
            AscensionChallengePaginator __instance,
            Dictionary<ChallengeManager.FullChallenge, int> __state)
        {
            Challenges.RestoreTemporarySortLevels(__state);

            // Re-evaluate visibility using the real unlock levels.
            if (__state != null && __state.Count > 0)
                __instance.LoadPage(__instance.pageIndex);
        }
    }

}
