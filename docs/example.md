# You built an app with AI. Do you know how it works?

Plant Log is a tiny app that remembers when you last watered each plant. AI wrote all of it: one Python file and two Docker files. It works. Its owner has never opened any of them.

This is how Takeback gets them from "it works" to "I can run it".

*The app, the commands and the screenshots are real, and you can [try them yourself](https://github.com/alexpitcher/Project-Takeback/tree/main/examples/plant-log). AI wrote the app for this page, with one common mistake left in on purpose. The conversation is made up to show how it goes. We ran it on Docker for Linux.*

## 1. Pick one job

> **Owner:** An AI built this for me. It works, but I don't know how. Where do I start?

> **Agent:** With one job you'll need to do. Let's change the title from "Plant Log" to "Our plants" without losing your list. Where do you think the list is saved?

> **Owner:** In the app, I guess?

> **Agent:** Let's find out on a test copy, so nothing real can get lost. Restart it first.

```sh
docker compose restart
```

> **Owner:** All three plants are still there. So it's fine?

## 2. Watch it go wrong

> **Agent:** Now change the title in `app.py` and update the app.

```sh
docker compose up -d --build
```

![Plant Log listing Peace lily, Fern and Basil](/assets/example/before.png "Before: three plants")
![The same app with its new title, Our plants, and an empty list](/assets/example/lost.png "After changing only the title")

> **Owner:** I only changed the title. Where did my plants go?

## 3. Understand why

> **Agent:** The app runs in a container, which is a throwaway copy. Restarting keeps the same copy. Updating throws it away and makes a new one. Your list was saved inside the old one.

> **Owner:** So every update would have wiped it?

> **Agent:** Yes, and nothing would have warned you. The list has to live outside the container, in a folder on your computer.

## 4. Fix it yourself

The agent explains the change. The owner makes it, in `compose.yaml`:

```yaml
    volumes:
      - ./data:/app/data
```

> **Owner:** So the left side is my folder and the right side is where the app looks?

> **Agent:** Exactly. Add your plants again, change the title and update it like before.

![Our plants, with Peace lily, Fern and Basil still listed](/assets/example/kept.png "The same title change after the fix")

## 5. Do it without the agent

> **Agent:** Now I'll stay quiet. Write down how it works in your own words. Then use only your notes to make a backup, restore it, and bring the app back after I stop it halfway through an update.

The owner ends up with one page: what runs, where the plants are saved, how to change the app, how to go back, and what to check when it's down. [Read the finished page](https://github.com/alexpitcher/Project-Takeback/blob/main/examples/plant-log/after/HOW-IT-WORKS.md).

If they get stuck, the notes are missing something. They add it and try again.

## What changed

| | Before | After |
| --- | --- | --- |
| Where's my list? | "In the app, I guess?" | In the `data` folder |
| Changing the title | Wipes the list, with no warning | Keeps the list |
| Going back to a backup | There isn't one | Four commands, already tried |
| The app disappears | Ask the AI | Check the folder, start it again |
| The agent's next job | It works alone | It has the same notes, and the owner can check its work |

The app gained two lines. The agent can still make every change. The difference is that its owner now knows what those changes do.

## Try it on yours

Open your project in your AI assistant and paste this:

```text
You built this project and I don't understand how it works.
Pick one job I'd need to do myself, such as updating it without losing data.
Work through it with me on a test copy. Don't touch the real one.
Ask what I think will happen before each step, then let me run it.
Explain what I got wrong in plain words. Let me make the fix.
Then stop helping while I write one page of notes and repeat the job from them.
If I get stuck, help me fix the notes.
```

Start small. One job is enough for the first time.

Want something less tidy? [Takeback on a real project](/peerforum/) found a backup that could look restored when it wasn't.
