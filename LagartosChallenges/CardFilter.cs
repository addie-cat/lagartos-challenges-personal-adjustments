using System.Collections.Generic;
using DiskCardGame;
using System.Linq;

namespace LagartosChallenges
{
    /// <summary>
    /// What the filter needs to know about a card, already mod-aware (death cards and modded costs included).
    /// Kept free of game types so the rules can be unit tested.
    /// </summary>
    /// <summary>
    /// What the filter needs to know about a card, already mod-aware (death cards and modded costs included).
    /// </summary
    public readonly struct CardTraits
    {
        /// <summary>The card's tribes.</summary>
        public IReadOnlyCollection<Tribe> Tribes { get; }

        /// <summary>Creates the traits.</summary>
        public CardTraits(IReadOnlyCollection<Tribe> tribes)
        {
            Tribes = tribes;
        }

        /// <summary>True when the card has no tribe at all.</summary>
        public bool Tribeless => Tribes.Count == 0;
    }

    /// <summary>
    /// The tribe and cost "X Only" challenges combined: a card passes when it matches any selected tribe
    /// (or the tribe group is empty) AND any selected cost (or the cost group is empty).
    /// </summary>
    public sealed class CardFilter
    {
        /// <summary>Tribe challenge → tribe it allows.</summary>
        private static readonly Dictionary<ChallengeKey, Tribe> TribeKeys = new Dictionary<ChallengeKey, Tribe>
        {
            [ChallengeKey.CanineOnly] = Tribe.Canine,
            [ChallengeKey.AvianOnly] = Tribe.Bird,
            [ChallengeKey.InsectOnly] = Tribe.Insect,
            [ChallengeKey.ReptileOnly] = Tribe.Reptile,
            [ChallengeKey.HoovedOnly] = Tribe.Hooved,
        };

        /// <summary>Every challenge that belongs to one of the two filter groups.</summary>
        public static readonly IReadOnlyList<ChallengeKey> FilterKeys = TribeKeys.Keys
            .Concat(new[] { ChallengeKey.NoTribeOnly })
            .ToList();

        private readonly HashSet<Tribe> tribes;
        private readonly HashSet<Tribe> tribeChoices;
        private readonly bool noTribe;

        /// <summary>Builds the filter from the run's active challenges (non-filter keys are ignored).</summary>
        /// <param name="active">Active challenge keys.</param>
        public CardFilter(IEnumerable<ChallengeKey> active, IEnumerable<Tribe> additionalTribes = null, IEnumerable<Tribe> additionalTribeChoices = null)
        {
            var set = new HashSet<ChallengeKey>(active);

            var vanillaTribes = TribeKeys
                .Where(k => set.Contains(k.Key))
                .Select(k => k.Value);

            tribes = new HashSet<Tribe>(vanillaTribes);
            tribeChoices = new HashSet<Tribe>(vanillaTribes);

            if (additionalTribes != null)
                tribes.UnionWith(additionalTribes);

            if (additionalTribeChoices != null)
                tribeChoices.UnionWith(additionalTribeChoices);

            noTribe = set.Contains(ChallengeKey.NoTribeOnly);
        }

        /// <summary>True when any tribe challenge (No Tribe included) is on.</summary>
        public bool TribeGroupActive => tribes.Count > 0 || noTribe;

        /// <summary>True when the filter restricts anything.</summary>
        public bool IsActive => TribeGroupActive;

        /// <summary>Tribes the face-down tribe choice may show (empty when the tribe group is off or only No Tribe is on).</summary>
        public IReadOnlyList<Tribe> AllowedTribeChoices => tribeChoices.ToList();

        /// <summary>Whether a card passes both groups.</summary>
        /// <param name="card">The card's traits.</param>
        /// <returns>True when it may be offered.</returns>
        public bool Passes(CardTraits card) =>
        !TribeGroupActive || card.Tribes.Any(tribes.Contains) || (noTribe && card.Tribeless);
    }
}
