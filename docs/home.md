# Check you can still run what your AI built.

Pick one job you normally leave to AI. Do it yourself, using only the written instructions. Fix whatever stops you.

Takeback is a guide and a worksheet for doing that. There's nothing to install. If you'd rather start with an agent, there's a set of instructions that has it inspect your project and report the gaps without changing anything.

## What it looks like on a real project

[PeerForum](https://github.com/alexpitcher/PeerForum) is a small self-hosted forum. We had an agent follow its README on a test copy to answer one question: if the forum broke, could its owner get last night's posts back?

- **Making a backup worked.** The README gave the exact commands.
- **Restoring it didn't always.** The README covered this in one sentence, with no commands. The obvious guess was to unpack the backup over the old files. After a crash, that ran without an error and restored nothing.
- **Taking over a half-finished update worked.** With the old version removed and the new one not started, the README's original start command brought every post back.

The fix was one tested command, and it's now in PeerForum's README. [See the whole example](/example/), including what we didn't test and why a person still needs to repeat it.

## What changes in how you work

| | Without Takeback | With Takeback |
| --- | --- | --- |
| AI finishes some work | It runs, so you move on. | You try one important job from the instructions before you call it done. |
| Something breaks | You ask the AI what to do. | You follow steps that someone has already tried. |
| AI stops halfway | You ask another AI to work out what happened. | You know where to look, what finished and what's safe to do next. |
| The next job | AI does it. | AI still does it. You know you could too. |

## Try it on yours

1. Choose one job that would hurt if you couldn't do it, such as restoring a backup or undoing an update.
2. Do it on a test copy, without AI or old chats. Write down where you get stuck.
3. Do it again, starting from a run that stopped halfway.
4. Mark each one ready, friction, blocked or unknown. Fix the worst gap, then try again.

[Get the worksheet and agent instructions](/toolkit/) or [read the full method](/method/).

## What it isn't

Takeback isn't against AI, and it doesn't limit what your agents can do. It won't certify a system or guarantee that a recovery will work. It tells you what you tried, what happened and what you still don't know.
