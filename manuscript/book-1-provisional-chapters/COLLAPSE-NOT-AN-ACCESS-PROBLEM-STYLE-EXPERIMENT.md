# Not an access problem

By then Crosslink was only the first part of the route.

It connected rooms and buildings. The university telephone exchange did something more useful: calls to local numbers were free. One of those numbers answered with a Unix system intended for students working on their theses from home.

If you had an account there, the Internet was on the other side.

By 1993 Koen had routes into machines in several countries. Some had been entered once and forgotten. Others needed maintenance: logs trimmed, password captures emptied before disks filled, tools moved when administrators changed things, other hackers noticed and removed if they were careless enough to attract attention.

Koen called this cleaning the boxes. The name made it sound almost civic.

He knew which machines had slow disks, which administrators worked late and which accounts belonged to people who had left. When somebody installed an update, he noticed. I helped because the systems were interesting and because Koen could use what I found.

One night in February, a patch arrived for a flaw we had been using. It would close our way into several machines. Koen was three residences away, checking which ones would be affected. I sat in Marit’s room and asked him to send the old and new versions of the software.

The file transfer took long enough for us to discuss whether it had died. Eva turned a page at the other end of the table. I put the coffee on to heat and returned before it was ready.

The flaw let an ordinary account gain control of the machine. The repair changed the code that handled multiplication. I compared the two versions, then looked at the code for division. It did almost the same work. The change had not been made there.

I went back to the repaired section and read it again.

```
[01:17] <Pvos> they fixed multiply
[01:19] <Kain> yes that is the content of the mail
[01:20] <Pvos> look at divide
[01:24] <Kain> in the patched one?
[01:25] <Pvos> both
```

I waited. There was no reply. I compared the sections again, looking for something I had missed.

Eva asked whether I wanted the last of the coffee. I said yes without looking away, and she put the pot beside my hand.

```
[01:34] <Kain> trying it
```

He stopped answering again. I fetched a mug. By the time he returned, I had drunk most of it without noticing the taste.

```
[01:49] <Kain> confirmed
[01:51] <Pvos> patched?
[01:53] <Kain> patched multiply. divide still opens
[01:55] <Kain> nice
[01:58] <Kain> we don't have to replace everything tonight
```

My shoulders dropped. I turned toward Eva.

“It works.”

She looked up.

“The other part,” I said. “They didn’t fix it.”

“Can I have my mug back?”

I had taken hers. I gave it back and she looked into it before putting it down beside her book.

Koen sent another machine name. I stayed while he checked the remaining ones, comparing versions when he asked. The patch had closed the way we knew and left another. By six, the university heating came on and pipes knocked in the wall. Koen asked whether there was any coffee left in Marit’s room.

I put another pot on.

<p class="scene-break">&#42; &#42; &#42;</p>

Koen was caught because a printer produced a page nobody had asked it to print.

The page contained part of a password file, three command lines and the name of a university machine that officially did not communicate with the student network. It emerged at eight forty in the morning in an administration office two buildings away from the room where Koen had been working the night before.

He told us this after his meeting.

We waited in Marit’s room because waiting outside the administrator’s office would have made us visible as a group.

Marit tried to make the afternoon ordinary. She made coffee, repaired the strain relief on a serial cable and found a terminal for two first-year students who had come looking for help.

Eva sat with a book open and did not turn a page.

Koen arrived shortly after four.

“Well?” Marit asked.

“I remain a student.”

Nobody laughed.

He took off his coat but did not sit down.

“They know enough. Not everything. Enough.”

“What did you say?” I asked.

“That I was testing something.”

“You were.”

“They did not find the distinction compelling.”

He looked tired rather than frightened. That worried me more. Koen usually converted fear into jokes before anyone else could see it.

“They said if there is one more incident, I leave. No committee, no second warning. They cancel my enrolment and send the file upstairs.”

“Upstairs where?”

“Wherever files go when people want police to read them.”

Marit closed the door.

Koen took a folded sheet from his pocket.

It was a list of machines, routes and accounts, handwritten in his compressed notation.

“We shut it down,” he said.

“All of it?”

“Everything that touches the university. Anything that can lead back through here.”

He put the list on the table.

“We remove the captures. Delete the forwarding addresses. Zephyr goes.”

“Zephyr isn’t on the university network.”

“I know.”

“We can move that route.”

Koen looked at me.

“Through Belgium,” I said. “Then nothing connects it back here.”

“No.”

“That would separate—”

“No. I don’t want a better route.”

“Then your account can disappear and somebody else can maintain it.”

It took me a moment to understand that I had said the wrong thing.

Longer to understand why.

“You’re still treating this as an access problem,” Koen said. “It isn’t about which account they can connect to me. I’m done.”

I looked at the list. Some accounts could be abandoned. Others could be transferred. A few routes shared machines, but that only meant we needed to find new ones.

“Let me have that a moment.”

I reached for the paper. Koen kept his hand on it.

“You have copies of my tools,” he said. “Who else has them?”

“I’d have to check.”

“Then check. I don’t want them passed on.”

“I can ask people.”

He waited. I had already started sorting the accounts in my head.

Koen picked up the paper and gave it to Marit.

Not to me.

“We remove them,” he said.

Marit looked at him.

“All of them?”

“All of mine. And anything you learned through me.”

That was a different requirement.

“How do you define through you?” I asked.

Eva closed her book.

“Some of the machines we found independently afterward,” I said. “The original route may have been yours, but—”

Koen pushed the empty chair under the table.

Marit laid the list beside the keyboard.

“Show me the first one,” she said.

For a moment he remained standing. Then he pulled the chair out again and sat beside her.

After dinner we began deleting accounts, capture files and forwarding addresses. Machines that had been familiar for months became names that no longer answered us. There was one at CERN Koen had maintained long enough to know which administrator worked late on Wednesdays. He deleted the account without comment.

A machine in Belgium took longer.

The route had become useful for other things.

I watched Koen remove it.

“There is another way in,” I said.

“I know.”

“The divide path still works.”

“I know.”

We had spent the night finding out which machines we could keep. I remembered waiting for his answer, then his request for coffee.

“That was the one we checked,” I said.

Koen took his hands off the keyboard.

“Yes. I want it gone.”

I could have explained how little of that was technically necessary.

For once, I understood that this would make things worse.

“Okay,” I said.

Koen waited.

Then he turned back to the terminal.

Near midnight Marit fed the paper list into the small shredder she used for association finances.

It jammed halfway.

Koen opened the lid, pulled out the strips and tore the rest by hand.

<p class="scene-break">&#42; &#42; &#42;</p>

Not long afterward, unauthorized access acquired a clearer legal meaning.

The change did not arrive as police at the door.

It arrived as jokes that stopped being funny.

Someone would mention an unguarded system and somebody else would ask how many years it was worth. A login prompt appeared in an IRC channel and nobody volunteered the obvious next command.

Some people stopped.

Others merely stopped talking about what they did.

Koen still came on Thursdays.

He repaired Crosslink cables, insulted my programs and stole food from whichever plate had been left closest to him.

But when someone mentioned a new system with a careless administrator, he became quiet.

Once, much later, I asked whether he missed it.

He thought for a while.

“I miss not knowing what it cost,” he said.

The kettle clicked off behind him.

He poured water into two mugs and handed me one.

“Do you still have my blue screwdriver?”
