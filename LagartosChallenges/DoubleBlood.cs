using DiskCardGame;

namespace LagartosChallenges
{
    /// the extra blood is added by <see cref="SacrificeValuePatch"/>. Only given to the Worthy Squirrel opening squirrel.
    public class DoubleBlood : AbilityBehaviour
    {
        /// <summary>Id the API assigned to this sigil (set in <see cref="Plugin"/>.Awake).</summary>
        public static Ability ability;

        /// <summary>The ability this behaviour implements.</summary>
        public override Ability Ability => ability;
    }
}
