# Longest Common Prefix: the stencil trick
#
# Start with the whole first word as your stencil (prefix).
# Hold it up against each other word, one at a time.
# word.startswith(prefix) asks one yes/no question:
#   "does this word begin with the WHOLE stencil?"
# No? Snip one letter off the END: prefix = prefix[:-1]. Ask again.
# Yes? Keep that shorter stencil and move on to the next word.
# The other words never change. Only the stencil shrinks.
#
# Early exit: if the stencil gets snipped to nothing (if not prefix),
# the words share no start at all, so return "" right away.
# Otherwise, when the words run out, whatever's left is the answer.
#
# Trace of ["flower", "flow", "flight"]:
#   start:   prefix = "flower"
#   "flow":  flower -> flowe -> flow   (flow fits, stop snipping)
#   "flight": flow -> flo -> fl        (fl fits, stop snipping)
#   words ran out, answer: "fl"
#
# Bugs I hit:
#   words[1] loops over the LETTERS of one word. words[1:] is the rest of the list.
#   " " is a space, not empty. The empty string is "".
#   Use repr() in print so an empty answer shows as '' instead of a blank line.
#
# Time: O(n * m), n words, m letters in the first word. Space: O(1) extra.

def lcp(words):
    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix=prefix[:-1]
        if not prefix:
            return " "
    return prefix

words = ["flower","flow","flight"]
print(lcp(words))