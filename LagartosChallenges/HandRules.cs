namespace LagartosChallenges
{
    /// <summary>
    /// Sacrifice-value rules for the Worthy Squirrel challenge.
    /// </summary>
    public static class HandRules
    {
        /// <summary>
        /// Blood a single card is worth when sacrificed.
        /// Worthy Sacrifice (3) beats Double Blood (2); anything else is 1.
        /// </summary>
        /// <param name="hasTripleBlood">Card has the vanilla Worthy Sacrifice sigil.</param>
        /// <param name="hasDoubleBlood">Card has this mod's Double Blood sigil.</param>
        /// <returns>Blood value of the sacrifice.</returns>
        public static int SacrificeValue(bool hasTripleBlood, bool hasDoubleBlood)
        {
            if (hasTripleBlood) return 3;
            return hasDoubleBlood ? 2 : 1;
        }
    }
}