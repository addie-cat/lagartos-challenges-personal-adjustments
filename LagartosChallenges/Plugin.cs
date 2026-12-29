using System.Linq;
using BepInEx;
using BepInEx.Logging;
using DiskCardGame;
using HarmonyLib;
using InscryptionAPI.Ascension;
using InscryptionAPI.Card;
using InscryptionAPI.Helpers;
using InscryptionAPI.Localizing;
using System.Collections;

namespace LagartosChallenges
{
    /// <summary>
    /// BepInEx entry point. Registers every challenge in <see cref="ChallengeCatalog"/>, the pelt starter decks and the Double Blood sigil,
    /// then applies the Harmony patches. Replaces the Unfair Hand and Pelt Starter Hands mods, so it refuses to
    /// load next to them.
    /// </summary>
    [BepInPlugin(PluginGuid, PluginName, PluginVersion)]
    [BepInDependency("cyantist.inscryption.api", BepInDependency.DependencyFlags.HardDependency)]
    [BepInIncompatibility("lucas.inscryption.peltstarterhands")]
    public class Plugin : BaseUnityPlugin
    {
        /// <summary>Unique plugin id.</summary>
        public const string PluginGuid = "lucas.inscryption.lagartoschallenges";

        /// <summary>Display name.</summary>
        public const string PluginName = "Lagarto's Challenges";

        /// <summary>Plugin version.</summary>
        public const string PluginVersion = "1.0.0";

        /// <summary>Plugin logger, shared with the patches.</summary>
        internal static ManualLogSource Log;

        /// <summary>Id of the Worthy Squirrel challenge (used by the absorbed patches).</summary>
        internal static AscensionChallenge WorthySquirrelChallenge => Challenges.Id(ChallengeKey.WorthySquirrel);


        private IEnumerator Start()
        {
            // Give other plugins a chance to finish their initialization.
            yield return null;

            var tribes = TribeManager.NewTribes
                .OrderBy(tribe => tribe.name)
                .ToList();

            Challenges.RegisterCustomTribeChallenges(PluginGuid);
            Challenges.InitializeOrdering();

        }

        /// <summary>
        /// Unity entry point: registers decks, challenges and the sigil, then patches the game.
        /// </summary>
        private void Awake()
        {
            Log = Logger;
            RegisterTranslations();
            PixelPortraits.Register();

            foreach (StarterDeck deck in StarterDecks.All)
            {
                StarterDeckManager.New(
                    PluginGuid,
                    deck.Title,
                    TextureHelper.GetImageAsTexture(deck.IconFile, typeof(Plugin).Assembly),
                    deck.CardNames.ToArray());
            }

            Challenges.RegisterAll(PluginGuid);

            // Rulebook entry so the sigil can be inspected; no other meta categories, so it never shows up
            // in totems, the sigil altar or random cards.
            DoubleBlood.ability = AbilityManager.New(
                PluginGuid,
                Translations.DoubleBloodName,
                Translations.DoubleBloodDescription,
                typeof(DoubleBlood),
                TextureHelper.GetImageAsTexture("ability_doubleblood.png", typeof(Plugin).Assembly)
            ).AddMetaCategories(AbilityMetaCategory.Part1Rulebook).ability;

            new Harmony(PluginGuid).PatchAll(typeof(Plugin).Assembly);
            Log.LogInfo($"{PluginName} loaded.");
        }

        /// <summary>
        /// Registers every <see cref="Translations"/> entry with InscryptionAPI, so the game's
        /// <c>Localization.Translate</c> (which looks texts up by their English version) finds them in any language.
        /// </summary>
        private static void RegisterTranslations()
        {
            foreach (var text in Translations.All)
            {
                foreach (var translation in text.Value)
                {
                    LocalizationManager.Translate(
                        PluginGuid,
                        $"{PluginGuid}.{text.Key}",
                        text.Key,
                        translation.Value,
                        LocalizationManager.CodeToLanguage(translation.Key));
                }
            }
        }

        /// <summary>True when the current run is a Kaycee's Mod run with Worthy Squirrel selected.</summary>
        internal static bool WorthySquirrelActive => Challenges.IsActive(ChallengeKey.WorthySquirrel);

        /// <summary>
        /// True when the current run is a Kaycee's Mod run with the given challenge selected.
        /// </summary>
        /// <param name="challenge">Challenge id to check.</param>
        /// <returns>Whether the challenge is active.</returns>
        internal static bool ChallengeActive(AscensionChallenge challenge) =>
            SaveFile.IsAscension && AscensionSaveData.Data != null &&
            AscensionSaveData.Data.ChallengeIsActive(challenge);
    }
}
