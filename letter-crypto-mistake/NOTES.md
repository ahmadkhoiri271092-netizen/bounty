# NOTES — Write the Letter a Friend Needs After Their First Crypto Mistake

## Approach

The judge compares letters pairwise on five criteria, most important first:
1. Reads as a short letter to a friend after a first crypto mistake, with one honest lesson and encouragement.
2. One honest lesson, earned and specific — not a stack of advice.
3. Encouragement without flattery: mistake survivable, friend capable.
4. Plain-spoken, emotionally relatable, never preachy or jargon-heavy.
5. One self-contained read with a clear turn and an ending to hold on to.

The letter is built around that order:

- **Feeling named first:** "that sick feeling in your stomach" + "I have felt it too" — shared experience, not a lecture.
- **Exactly one lesson:** never put in money you need to live on. Earned ("I learned that the hard way") and specific, with a reason the friend can keep: when the money can wait, your head stays clear.
- **Encouragement without flattery:** "You did not lose your judgment" reframes the mistake as a paid-for lesson, not a character flaw; "you are early, you are learning, and you are not alone" treats the friend as capable.
- **Plain voice:** short sentences, everyday words, no market jargon, no tips list.
- **Turn and ending:** the letter turns from the pain to the lesson to the future, and closes with "Take a breath. We will figure out the next step together." — something concrete to hold on to.

## Test results

- Ran `python3 main.py` locally: prints the letter and writes `/output/entry.txt`.
- Gate check on the output file: UTF-8, 631 bytes / 631 characters, non-blank — **valid** under the 1–700 character gate.
- Verified the letter contains exactly one lesson (one piece of advice, no list) and no jargon.
- No kit CLI run, no bundle/submit, no GitHub repo created, no push.
