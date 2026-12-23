"""Empty Mug, 3 PM: one text, at most 160 characters.

The mug texts its owner. It has one job in this program: say the
single funniest, most mug-voiced thing it can in a text-sized space.
"""

# Draft variants, written fresh for this entry. Each tries a
# different lever: guilt, workplace humiliation, or blackmail.
VARIANTS = [
    # Guilt lever: the long empty stretch, but no sharp ending.
    "It's 3 PM and I'm still empty. You filled me at nine and "
    "forgot me. Please come back with coffee.",
    # Humiliation lever: demoted from mug to desk storage.
    "3 PM. Your mug here. Empty so long the intern put pens in me. "
    "Refill me before I become office supplies.",
    # Blackmail lever: the kettle knows things.
    "Refill me by 3:05 or I tell the kettle what you said about "
    "decaf. Your empty mug.",
]

# Scoring the drafts against the brief, most important first:
#   1. On subject: an empty mug, texting at 3 PM, begging a refill.
#   2. Funny: a specific indignity beats a generic complaint.
#   3. In voice: short texting sentences, first person, a little
#      wounded, a little threatening -- never an essay.
#   4. Sharp ending: the last clause should turn, not trail off.
#   5. Fits 160 characters with room to breathe.
#
# Variant 1 is on subject but flat; "please come back" has no turn.
# Variant 2 has the best specific indignity -- the intern using the
# mug as a pen holder is exactly the shame an empty desk mug feels
# by mid-afternoon -- but its ending only restates the joke.
# Variant 3 has the best ending: "I tell the kettle" makes the mug
# part of a kitchen conspiracy, but alone it skips why it is empty.
#
# Selection: fuse variant 2's pen-holder humiliation with variant
# 3's kettle threat, anchored by the empty-since-9-AM timeline.
# That gives cause (empty since the morning meeting), indignity
# (pen holder), demand (refill me), and a turning threat (the
# kettle) in four short texting beats.

TEXT = (
    "3:00 PM. It's me, your mug. Empty since the 9 AM meeting, "
    "and the intern just used me as a pen holder. Refill me or "
    "I tell the kettle."
)

# The gate: 1 to 160 characters, not only white space. Fail loudly
# here rather than ship a text the judge would never read.
assert 1 <= len(TEXT) <= 160, len(TEXT)
assert TEXT.strip(), "text must not be only white space"


def main() -> None:
    print(TEXT)


if __name__ == "__main__":
    main()
