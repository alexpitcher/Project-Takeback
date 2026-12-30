# On a real project: getting a forum's posts back

[PeerForum](https://github.com/alexpitcher/PeerForum) is a small self-hosted forum that runs in Docker. On 29 December 2026 we took one job, recovering its posts, and had an AI agent work through it with the Takeback method on a test copy with made-up posts.

## The question

If the forum broke tonight, could its owner get the posts back using only the README?

## What we found

| Job | Result | What happened |
| --- | --- | --- |
| Make a backup | Ready | The README's commands worked as written. |
| Restore the backup | Friction | It can be done, but the README had no commands, and the obvious guess can fail without telling you. |
| Take over a half-finished update | Ready | The README's original start command brought every post back. |

## Where it went wrong

The README's whole restore instruction was: "Restore into an empty data volume while the forum is stopped, keeping file ownership." It didn't say how to empty the volume or unpack the backup.

The obvious guess is to unpack the backup over the files already there. We tried that in two situations:

- **After stopping the forum normally,** it worked.
- **After a crash,** it didn't. The command finished without an error and the forum started, but the posts were the ones from before the restore. Nothing had been rolled back.

The cause is a file the backup doesn't contain. PeerForum's database keeps recent changes in a separate file until it closes properly. A crash leaves that file behind, and the database applies it again on top of the restored copy.

A crash is when you're most likely to need the backup.

## The fix

One command, which is now in [PeerForum's README](https://github.com/alexpitcher/PeerForum#updates-and-backups). It checks that the backup can be read, empties the volume, then unpacks the backup. Run it from the folder that holds the backup. It permanently replaces the forum's current posts and accounts.

```sh
docker stop peerforum
docker run --rm -v peerforum-data:/data -v "$PWD:/backup" alpine sh -c \
  'tar -tzf /backup/peerforum-backup.tar.gz >/dev/null &&
   find /data -mindepth 1 -delete &&
   tar -xzf /backup/peerforum-backup.tar.gz -C /data'
docker start peerforum
```

We repeated the crash and ran this instead. The posts from the backup came back and the newer ones were gone, as they should be. With the backup file missing, it stopped before deleting anything.

## Taking over halfway

Updating PeerForum means removing the old container and starting a new one. We stopped between the two, as if an agent had disappeared mid-update. Docker listed no forum at all, but its data volume was still there. Running the README's original start command brought back every post.

## What this changes

Before, the owner had a backup and a sentence. They could have restored it, seen no error and believed it had worked. Now the command is in the README, they can do it themselves, and an agent can follow the same steps.

## What we didn't test

- A person hasn't repeated it by hand yet. The results show the README's steps work or don't, not how easy a person finds them.
- We built the forum from its source code at commit `bd17472` instead of downloading the published image.
- We tested the fix with plain Docker and Docker Compose, but not on Unraid.
- We didn't test going back to an older version of the forum.

[Try it on your own project](/toolkit/).
