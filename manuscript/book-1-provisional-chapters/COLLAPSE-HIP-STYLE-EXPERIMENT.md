# The first thing we built was a queue

The first thing we built at HIP was a queue.

It was August 1997, and Hacking in Progress would open near Almere at the end of the week.

The camp had not opened. There were no participants, no talks and no network. There was a field beside the woods, several rented structures in various stages of becoming tents, a collection of cable drums, two generators, portable toilets nobody had positioned correctly, and forty volunteers who had all arrived believing they were early enough to avoid waiting.

They waited beside a folding table while Marit tried to determine which names on her printed list corresponded to which handles in front of her.

I had taken three days off from the company where I worked. My official role there was software architect, which meant I wrote the parts everyone else depended on and attended demonstrations where customers asked whether the Web was a passing fashion. At HIP I had volunteered for networking because the word was broad enough to avoid a specific obligation.

Marit saw me and pointed toward a trailer.

“Power team needs to know where network wants the first distribution point.”

“Where is the site plan?”

“Network has it.”

“Who is network?”

“You, apparently.”

I found the site plan inside the trailer under a stack of volunteer lists. It showed neat rows of tents and straight paths. Outside, the first volunteers had already placed two structures in locations that contradicted it. A delivery truck stood where the main route should be. The ground near the intended network tent was softer than anyone had expected.

I was holding the plan in the field when a woman carrying a clipboard asked whether I knew when registration would have power.

“No.”

“Who does?”

“Possibly power.”

“They said network.”

“Network said power.”

She looked at the plan, then at the field.

“Good. We have a functioning bureaucracy.”

Her name was Renske. She had arrived with people working on the information desk, volunteer coordination and transport from Almere. She referred to routers and cable drums alike as *network things* and carried a page covered with names, arrows and times.

“Registration needs one terminal, one printer and light,” she said. “The terminal needs the network. The printer apparently needs a computer but nobody brought the cable. The people putting up the information tent need to know whether they can move it three metres. The toilets need to move twenty metres unless we want everyone arriving at the camp to queue through them.”

“The toilets are not network.”

“They are in the same physical universe.”

We moved the information tent first. The network point moved with it. Power objected, then discovered the new location shortened one of their cable runs. The toilets moved last, after a tractor became available and someone found the person with the correct key.

By afternoon, the field had acquired paths made by use rather than planning. Each new tent altered where the next one could go. Cables crossed routes people preferred. People stepped over them until enough feet had established that the cable, not the people, would have to move.

The IP-address problem appeared before the network did.

Hundreds of machines would arrive. Many would run operating systems that did not understand the same automatic configuration. A central database would require someone to maintain it, software to query it, and a reliable system available before the systems it administered.

One of the volunteers, a friend of a friend named Joris, opened a cardboard box full of painted clothes-pegs.

“DHCP,” he said.

Marit picked one up. It was red and had a number written on it.

“That is a peg.”

“Peg-dhcp.”

He had painted the pegs in several colours. Each colour represented a subnet. Each number represented the final part of an address. When someone connected a machine, they took an available peg and clipped it to their network cable. If the peg was gone from the line in the network tent, the address was in use. When the machine left, the peg came back.

“No daemon,” Joris said. “No client compatibility. No database corruption. Human-readable lease state.”

“What if someone keeps the peg?” I asked.

“Then they have stolen an IP address in a form we can see.”

Renske turned one over in her fingers.

“And if they take the wrong colour?”

“We explain colours.”

“To two thousand five hundred people?”

“We paint a sign.”

She looked at me.

“Does this count as networking?”

“It might be the purest networking here.”

By evening, clotheslines in the network tent held rows of pegs. Volunteers clipped test addresses to cables. Someone added a handwritten sign: **PLEASE RETURN YOUR INTERNET WHEN LEAVING**.

The joke spread faster than the instructions.

The site filled gradually. Vans arrived from Germany, Belgium, Britain, France and places farther away. People who had known one another for years through handles met beside piles of tent poles and failed to recognize each other. Introductions happened twice: once with names, once with the names that mattered.

“Pvos?”

I turned. The man pointing at me was taller than his writing style.

“Spook?”

He had joined our Thursday evenings through the terminal. We had never met in person.

“You have hair,” he said, then looked annoyed at the sentence. “Obviously you have hair. I just never put any on the text.”

“So do you.”

“Yes, but I knew that.”

We shook hands, then stood without anything else to do. Online, we could speak while looking somewhere else. In the field, eye contact became another protocol neither of us had implemented.

Renske appeared carrying a roll of tape.

“Pieter, registration printer. It prints one site map and then stops.”

“Why me?”

“Because you are standing still.”

The printer problem was not a printer problem. A failed job remained in the spool and produced another temporary file each time someone tried again. Spook found the spool directory. I found why it was not being cleared. Renske found the volunteer who knew which version of the map was current.

When the next map emerged, three people cheered. It showed little more than fields, paths and broad camping areas, but without it registration had been pointing into the distance and saying *somewhere over there*.

By midnight, registration had light, the network tent had power, and the first router could see a line beyond the field. The toilets were still in the wrong place, but in a different and less catastrophic way.

Renske sat on a folded tarpaulin and ate bread from a paper bag. I sat beside her because all other horizontal surfaces held equipment.

“Have you put your tent up?” she asked.

“Not yet.”

“Neither have I.”

She folded the top of the bag down so she could reach inside.

“I spent an hour asking volunteers whether they had eaten.”

“How many hadn’t?”

“Thirty-seven. Three said beer counted, so I put them in the same column.”

She handed me half the bread. I had eaten most of it before I thought to ask what was in it.

Across the field, pegs moved from the clothesline to cables. Lights appeared inside tents.

# Your Internet is blue

By Friday afternoon, the field contained more computers than the company where I worked and fewer dry chairs than Marit’s student room had once contained.

People arrived carrying desktop cases in towels, monitors strapped into car seats, coils of cable, tents they had never assembled, crates of club-mate and equipment whose value was expressed entirely through stories. The road into the campsite narrowed until cars queued among trees. Volunteers directed them into parking areas that had existed only on the latest revision of the map.

Registration handed out site maps and schedules faster than the printer could replace them. The network tent distributed painted pegs. The radio station broadcast instructions, music and accusations. Someone erected a fake gravestone for Bill Gates near the entrance. Someone else placed flowers beside it.

The field became dense with names.

Not legal names. Handles.

A German I had argued with for three years about encryption turned out to be a woman with a baby tied against her chest. An American whose messages read like declarations of war spoke so quietly that everyone leaned toward him. A programmer from Poland recognized Koen by a function name he had used in code posted years earlier. People who had never met embraced. People who had met online every night stood beside each other and stared at the ground.

My assigned network work should have ended once participants began arriving. It did not. Every machine introduced a new interpretation of Ethernet. Some cards refused full duplex. Some cables had been made by people who considered wire order an authoritarian suggestion. Participants took pegs of the wrong colour, entered the right address with the wrong netmask, or configured someone else’s address because they had used it at home for years and regarded it as personal property.

The peg system survived all of this better than software would have. A duplicate address could be investigated by locating two cables with the same number, or one numbered cable and one person who had ignored the pegs. The state of the network hung on clotheslines where anyone could inspect it.

“Your Internet is blue,” Renske told a man at registration.

“I requested red.”

“You requested power near the political tent. That area is blue.”

“Who decides that?”

“The person who painted the pegs.”

He looked toward the network tent, saw the rows of coloured wood, and accepted the answer.

By Friday, Renske carried a radio and three pencils, none of which remained in the same pocket for long. She spent most of the day locating volunteers, finding missing equipment and explaining to impatient people that the camp contained no hidden professional staff.

We crossed paths repeatedly without speaking for more than a minute.

At noon she needed a route added to the site map because people were walking through a tent line.

At two she brought a boy whose borrowed monitor displayed only green and asked whether anyone could make it display the other colours. Spook opened the connector and bent one pin back into place.

At four she asked whether the network could reach a small tent being used by people translating talks. I said the cable run would be inconvenient. She said the translators had already translated the word *inconvenient* into four languages and remained unconvinced.

We ran the cable.

Late in the afternoon, something bit the back of my knee.

I slapped at it and saw a large horsefly fall into the grass. The bite hurt, then stopped hurting. I forgot it.

By evening the knee had become hot and swollen enough that bending it required planning. The first-aid volunteer drew a circle around the redness with a pen and told me to return if it spread.

“Do you have antihistamines?” I asked.

“We have water, towels and several opinions.”

I chose water and a towel.

For the next two days I crossed the camp carrying a plastic bucket half full of water. When the swelling became unbearable, I sat, soaked the towel and wrapped it around my knee. The bucket acquired practical uses unrelated to me. People borrowed it to extinguish a small fire, wash mud from a connector, carry tent pegs and cool bottles of beer. Each time it returned with less water and a new explanation.

Renske found me beside the radio tent, rewrapping the towel.

“You know there are people here whose assigned role is medical?” Renske asked.

“I spoke to them. They provided the towel.”

“They also told you to keep walking on it?”

“No. There are three network faults.”

“There will still be three network faults if you sit down for half an hour. If your leg falls off, there will be three faults and a much more interesting problem.”

“There might be four by then.”

She crouched and inspected the pen line. The redness had not crossed it.

“Fine,” she said. “But you’re eating with us at seven. I don’t care which fault you’re in the middle of.”

“Who is *us*?”

“Marit and Eva. And whoever else is there.”

She left before I could answer.

That evening, the first formal talk I attended lasted twelve minutes before the power failed.

It concerned telephone switching and the increasing use of software inside systems whose operators still described them as hardware. The speaker had just explained that a modern network could fail because a control message travelled farther than the call it governed when every light went out.

The audience cheered.

Emergency lamps came on. Someone shouted that this proved the thesis. Outside, generators changed pitch. The radio continued for another thirty seconds, then disappeared.

I stood too quickly and my knee refused. A stranger caught my arm.

“Easy.”

“I am fine.”

“Everyone who says that at a hacker camp is carrying either an injury or a root shell.”

He helped me out of the tent.

The failure was not total. One generator had stopped. A distribution panel feeding the talk tents and part of the network had tripped. The network remained alive in fragments, which was worse than going dark cleanly. Machines could reach local neighbours but not routes beyond the affected switches. People began changing configurations before anyone knew the cause.

In the network tent, Joris was standing beneath the clotheslines of pegs.

“Tell people not to reconfigure,” he said.

“How?”

“The network is down.”

The radio was down. The public-address system had no power. We sent runners.

Renske arrived with four volunteers and a list of locations where people were reporting failures. She read them aloud. I marked which shared power distribution and which only shared rumour. Spook checked switches. Joris checked routing. A volunteer from the power team traced cables toward the failed panel.

The fault turned out to be ordinary: water where water should not be, a connector with inadequate protection, and one safety device performing its exact purpose.

The recovery was less ordinary because several hundred people had altered their machines while the system was unstable. Duplicate addresses appeared. Routes looped. One participant had decided the outage justified installing a private DHCP server, which began offering incorrect configurations to anyone who asked.

Joris held up a red clothes-peg.

“This,” he said, “never lies.”

“The people using it do,” Spook said.

“That is outside the protocol.”

We restored the network in layers. Local segments first. Core routes. External line. Registration. Radio. Talks. Each return produced applause from people who could see only their part.

By the time the lights came back in the telephone tent, the speaker had left for dinner.

At seven forty, I remembered Renske’s instruction.

The eating area was a collection of tables under canvas. The meal had become bread, soup and whatever people had added without consulting one another. Renske sat with Marit, Eva, two translators, a radio volunteer and a woman I recognized only as the German cryptographer with the baby.

I could not see an empty chair until Renske moved her bag from one beside her.

“You’re late,” she said.

“The network failed.”

“We noticed. Half the table has been listening to people explain why their part was the important part.”

I sat.

Nobody asked me to explain the failure. They were discussing whether tomorrow’s programme had too many talks and not enough time for people to meet. Eva believed the distinction was artificial because meetings occurred during bad talks. Marit said this was not a reason to schedule more bad talks. The translator beside me was trying to eat while annotating a printed programme in three languages.

The baby woke and began crying. The German woman continued her sentence while shifting the child against her shoulder. Someone passed her bread without pausing the argument.

I listened.

The conversation moved across politics, food, code, childcare, travel, access and the cost of international telephone calls. I missed half the connections. Nobody waited for me to catch up. Nobody required that I did.

When the soup reached me, it was cold.

I ate two bowls.

After dinner, the camp became less legible.

In daylight it had departments. Network. Registration. Talks. Food. First aid. Radio. At night the paths filled, music began in several places, and the same tent might contain a cryptography discussion at one end and dancing at the other. People carried monitors through darkness. Flashlights moved behind canvas. The network lights blinked in rows like a second, smaller city designed by insects.

Koen had come for the weekend despite saying for years that he was finished with hacker gatherings.

I found him outside a tent where someone was demonstrating a payphone modification. He was drinking beer with Spook and three people I did not know.

“You came,” I said.

“I was told there would be no crime.”

Spook raised his bottle. “A tragic misunderstanding.”

Away from the old Thursday table, Koen looked older. Not much older. Enough that I could see work, rent and decisions in the way he watched the demonstration without moving closer.

“How is the leg?” he asked.

“Functional.”

“You’re carrying a bucket everywhere, Pieter. That isn’t normally evidence of a functioning leg.”

“The bucket is also functional.”

He introduced me to the others by handle. One ran an Internet provider in London. One maintained systems for a German university. One had come from Budapest with a computer held together by tape. They had all known Koen online before I knew him in person.

The conversation continued around me. They spoke about systems we had once entered without permission and now maintained for salaries. The jokes remained the same. The verbs had changed.

A burst of pirate radio came from a speaker tied to a tree. The presenter announced a missing child, a found toolkit, a changed talk location and an unverified claim that the Belgian tent had better beer. Somebody nearby responded by attempting to jam the signal. The broadcast dissolved into noise, returned, and named the jammer with affectionate precision.

Koen smiled.

“Do you still miss the old work?” I asked.

Koen watched Spook explain something to the university administrator from Germany. “I miss when every no meant they were boring and we were right.”

“You were good at it.”

“I’m still good at it.” He drank. “That turns out not to answer everything.”

Someone called his handle from across the path. He raised a hand and went to join them.

I remained where I was until somebody asked whether the bucket belonged to first aid.

Near midnight, Renske found me at the edge of the field where the noise thinned into trees.

“I have a job for someone who cannot run,” she said.

“I can run.”

“Not in a way anyone wants to witness.”

A participant had arrived on the last shuttle without a tent. His friends were delayed. The volunteer sleeping area was full. Renske wanted someone to help locate space and bedding.

“Can he borrow a tent?” I asked.

“Nobody at the desk has one spare.”

We walked slowly because of my knee and because the paths had changed again. The participant, a nineteen-year-old from Denmark, carried a computer case, a sleeping bag and no coat. He had assumed August meant warm.

We found space in a large tent shared by people from several countries. Someone objected that it was already full. Renske asked how many people were sleeping there. Nobody knew. I counted bags, mats and unused floor shapes. There was space if two boxes moved and one table rotated.

The table owner said the network cable would not reach.

I found a longer cable.

The Danish participant put down his computer and thanked us with the intensity of someone who had spent the last hour imagining sleeping outside.

On the way back, Renske said, “You enjoyed that.”

“The cable reached.”

“I noticed.”

“He can sleep somewhere now.”

“Yes.”

She was smiling.

“What?”

“Nothing.”

We stopped near the lake. The camp noise reached us as separate layers: bass, radio speech, laughter, generators, someone hammering metal long after hammering metal could be useful.

Renske sat on the grass. I lowered myself beside her with my leg straight.

“Why are you here?” I asked.

“At the lake?”

“At HIP.”

She considered the question instead of producing the quick answer I expected.

“Friends, mostly. Politics and curiosity as well.” She pulled grass apart between her fingers. “I helped at a media centre last year, and every interesting person there seemed to know somebody interesting who was coming here. Also, most public discussions about the Internet are conducted by people who have never watched anyone use it for anything except sending a memo.”

“Use it for what?”

She laughed. “Exactly. That is already a better question.”

“My mother thinks this is a computer fair. My father thinks it is a criminal conspiracy. They are both disappointed that the tents are ordinary.”

“What do you think?”

“I think everybody came to build the interesting parts,” she said. “Radios, networks, arguments about freedom. Then the toilets are wrong and half the volunteers forget to eat.”

“That is unfair. Registration is infrastructure.”

“So are toilets, and I will remain upset about sanitation until the revolution develops intestines.”

I laughed. The movement hurt my knee. Renske laughed too, although I was not sure which part she found funny.

We sat without speaking. Silence with another person usually accumulated pressure until I had to fill it or leave. This silence did not. The camp existed behind us. The dark water existed in front.

After a while she said, “Are you bored?”

“No.”

“You look bored.”

“I’m trying to work out whether you want to be alone.”

Renske looked at me. “I thought you wanted me to leave.”

“I don’t.”

“Oh.”

She pulled another blade of grass apart. “Good.”

A cheer rose from the field. The radio announced that the external connection had reached a new speed. Somewhere, a machine began playing a melody through its internal speaker.

Renske stood.

“I have to find the night-shift volunteers.”

“Do you want help?”

“No. I know where they are.”

She left along the path, greeting three people before the darkness hid her.

I stayed beside the lake until the wet towel around my knee became warm.


On Saturday morning, thunder moved across the polder before the rain arrived.

The clouds were visible from everywhere because the land was flat. People pointed at them, made jokes about surge protection, and continued carrying equipment between tents. The radio warned everyone to unplug external antennas if the storm came close. The warning was repeated in English and German. Someone translated it into mock Latin.

The rain began during a discussion about censorship.

The political tent filled beyond capacity. Water struck the canvas hard enough to become part of every sentence. The speakers disagreed over whether infrastructure should remain neutral, whether neutrality concealed power, and whether technical people had a duty to resist laws they considered unjust. The audience disagreed more efficiently.

A man near the entrance said that cryptography made government irrelevant.

A woman with mud on both knees asked who would protect people without the knowledge or money to secure themselves.

Someone replied that education was the answer.

She asked who paid for education.

The man said markets would provide.

The tent made a collective sound.

I found myself defending the value of publishing tools nobody could revoke. Another participant argued that making a capability available did not distribute the ability to use it. We were both correct and therefore became louder.

Renske stood near the back, holding one side of the tent where rainwater had pooled overhead. When the discussion ended, she asked four people to help push the water off before the canvas collapsed.

I helped lift the canvas with a pole. Cold water poured down the far side and flooded someone’s boots.

“Higher,” Renske said while we pushed upward.

I changed my grip. “The pole is slipping.”

“I know. Mine is pouring water into my sleeve.”

“That doesn’t mean—”

“Pieter. Hold the roof.”

The storm passed. Tents leaked. The external connection survived. Several private systems did not. People moved equipment, shared dry space and argued over whose extension leads had caused which failures.

By afternoon the sun returned with insulting brightness.

My knee was worse. The pen circle had vanished beneath new swelling. The first-aid volunteer produced antihistamines from a box that had arrived with another volunteer and told me to stop pretending water was medicine.

Renske brought food without comment and sat while I swallowed the tablets. She had a volunteer list on her knee and crossed out three names while I ate.

By Saturday night, the field was louder than before the storm.

I moved through it slowly with my bucket. Every few metres someone called a name I knew from a screen. Conversations began in the middle. References crossed countries. A person I had never met handed me a disk containing code I had discussed with him for months. Someone from New York described a gathering happening there at the same time and the fragile links intended to connect the two events.

Sunday morning began with a queue for coffee and a dispute about whether coffee was infrastructure.

The person serving it said yes. The network volunteer waiting for it said only when available. Renske said the distinction could be resolved by refusing service to anyone who answered incorrectly.

I joined the queue with the bucket. Someone farther back called me Pvos. A man behind me heard the name and began discussing a piece of code I had posted two years earlier. He had modified it for a radio project in Spain. Before HIP, this would have been an exchange of mail spread across weeks. Now he drew the changes on the back of the programme while we moved toward coffee.

At the front of the queue, he noticed my knee.

“Horsefly?”

“Yes.”

“In Spain they are worse.”

This appeared to be offered as comfort.

Later, I stopped at the publication tent. The source code of PGP had crossed the Atlantic as printed books because American law treated paper differently from software. Volunteers had scanned the pages and corrected the recognition errors.

The books were thick, inelegant volumes printed in a typeface chosen for machines rather than eyes. Several pages had handwritten marks beside ambiguous characters. A zero mistaken for the letter O could break a line. I bent closer to look at one of the marked pages while people behind me tried to see the screen.

When the build succeeded, the room reacted before the person at the keyboard did. Applause moved through the tent and outside it. Someone called out a mirror address. Another address went onto the board. I was still copying it when a volunteer asked us to move because the next talk needed the table.

A woman from Prague asked me to look at a routing problem. The fault belonged to her machine, but the solution came from a French participant who spoke little English and communicated through commands typed directly at the keyboard. The three of us solved it without learning one another’s legal names.

When the route came up, the Prague machine downloaded mail. She read one message, covered her mouth, and left the tent without explanation.

The French participant looked at me. I looked at him.

He closed the terminal window and checked the cable again.

# Call when nothing happens

Outside, camp infrastructure had already begun to contract. Participants with long journeys were taking down tents. Cars moved carefully between pedestrians.

In the network tent, the clotheslines had begun to empty without anyone managing the process. Some participants returned their pegs. Others left them clipped to cables, dropped them under tables or carried them home without noticing.

Joris pulled down one of the lines. The remaining pegs slid together in his hand.

“Are we keeping those?” I asked.

“They’re clothes-pegs.”

He dropped them into a box containing tape, loose connectors and things nobody wanted to identify.

Renske found me by the clotheslines.

“You’re needed at the information tent.”

“For what?”

“To carry boxes.”

“My knee.”

“You have arms.”

We carried boxes.

The information tent contained lost property, outdated site maps, paper schedules, volunteer lists, two broken radios and a collection of messages for people known only by handles. Renske sorted them into categories that existed only long enough to empty the tent.

A wallet went to registration. A jacket went to the radio announcement pile. A note for an American cryptographer went to someone who knew which tent he had slept in. A child’s red boot sat alone on the table.

“Did you ever find the child?” I asked.

“Three times. Different children.”

“And the boot?”

“No.”

She put it in a box marked **KEEP UNTIL LAST**.

“You’re leaving tonight?” she asked.

“Tomorrow morning. I promised to help with the network teardown.”

“I leave tonight if the shuttle exists.”

“You could stay.”

“I have work on Monday.”

“So do I.”

“That is not a reason to stay.”

I looked at the volunteer list because it contained clear columns.

“Will I see you again?” I asked.

The question came out more directly than I had intended. Renske stopped sorting.

“You have my email address.”

“That is not the same.”

“No.”

She wrote a telephone number on the back of an outdated site map and handed it to me.

“Call when nothing happens,” she said.

I folded the map along an existing crease and put it in my pocket.

<p class="scene-break">&#42; &#42; &#42;</p>

By Monday morning, HIP looked less like a failed festival than a successful evacuation.

The people had gone first. They left compressed traces: flattened grass, cable marks, rubbish collected into black bags, tent stakes missed in the soil, circles where groups had sat, handwritten signs whose instructions no longer referred to anything.

The machines left next.

Network switches were powered down one segment at a time. External routes disappeared. Cables came out of tents, out of trees and out of shallow trenches where they had been placed to stop people tripping over them. Each cable had to be checked, rolled and assigned to an owner. Cables without owners went into a communal pile that everyone denied creating.

My knee had improved enough to bend halfway. The bucket remained with me because it had become easier to carry it than explain why I no longer needed it.

Marit stood in the network tent with a clipboard, reading numbers from equipment labels.

“Switch seven.”

“Loaded,” someone answered from outside.

“Router three.”

“Whose?”

“That is what the label is meant to tell us.”

“The label says *do not steal*.”

“Then put it in the not-stolen van.”

Joris took down the final clothesline. Several pegs fell onto the ground. He picked up the nearest ones and left another in the grass when someone called for help with a switch.

No one counted them.

One of the fallen pegs snapped beneath a boot as we carried the equipment outside.

Spook was dismantling a rack with two Germans and an electrician. Koen had left during the night after promising to visit and refusing to specify when. Eva was somewhere near the talk tents helping pack borrowed chairs. Renske was already home or at work or sleeping on a train.

I checked the network status from habit. Only the core remained, connecting the volunteers still on site. The external line was scheduled to go down at noon. After that, the camp would become local again.

A participant’s abandoned machine remained online in a small tent. Its monitor displayed an IRC channel filled with people discussing the event from elsewhere. Some had attended and returned home. Some had followed through radio streams and reports. Some were in New York. One person in Finland asked whether the peg system had actually worked.

I typed:

```
<Pvos> it worked because people could see it
```

Someone replied:

```
<obelix> that is not a protocol property
```

I looked at the box of pegs.

```
<Pvos> it was here
```

At eleven fifty, we warned the remaining volunteers that the outside link would disappear. Nobody listened because everyone who needed the link believed someone else needed it more.

At noon, the route dropped.

The IRC channel froze. The cursor remained on the line beneath my last message. The machine still worked. Crosslink had taught me that a connection ended when a relay opened. Here there was no click. One network simply ceased being reachable from another.

I shut down the machine and carried it to the loading area.

The work accelerated after the network went dark. Without messages arriving, the field became the only place available. We dismantled the network tent. Poles came apart. Canvas folded badly, then more badly, then entered a bag through collective force. The table where the source-code books had stood went into a truck. The boxes of PGP source had already left with people who would copy what the books had become.

The information tent was almost empty. The child’s red boot remained in the **KEEP UNTIL LAST** box.

“Radio announce it again?” I asked the volunteer packing the box.

“Radio is gone.”

“Then keep it.”

“For how long?”

I had no answer.

We put the boot with the bags waiting for the shuttle, in case its owner appeared before we left.

At the eating area, rubbish bags outnumbered people. A woman scraped dried soup from a pot large enough to bathe in. Two volunteers argued about whether several crates belonged to the food team or the Belgian tent. A man who had delivered bread all weekend slept beneath a table while others worked around him.

Nobody gave a closing speech.

A power cable came loose from the grass. A tent folded. The radio frequency fell silent. The final toilet went onto a truck.

The last structure standing was registration.

Its printer had survived the camp. Renske’s revised maps, volunteer lists and handwritten corrections covered the table. The original site plan lay underneath them, its straight paths contradicted by nearly every note added later.

Marit found me looking at the empty field.

“Van leaves in twenty minutes.”

“I am taking the train.”

“Why?”

“My ticket is for the train.”

“You can change plans.”

“I already have the ticket.”

Marit looked at me, then handed me one end of a cable.

“Help with the last one, then.”

The cable ran from the former network tent toward the site entrance. It had been placed early, before paths changed around it. People had stepped over it, driven over it and covered part of it with sand. We followed it across the field, pulling it free.

Near the entrance, it passed beneath the fake gravestone for Bill Gates. The flowers had wilted. Someone had added a note saying **REBOOT IN PEACE**.

Marit lifted one side of the stone while I pulled the cable.

“It is caught on something,” she said.

“The cable or the grave?”

“Both.”

We pulled it free and rolled the cable toward each other. The loop grew heavy between us.

“Are you going back to the company tomorrow?” she asked.

“Yes.”

“Do you like it there?”

“The work is interesting.”

Marit continued rolling the cable without replying. The loop between us grew larger.

“I don’t know yet,” I said.

“What do they build?”

“Websites, and a system for building them. I designed the core.”

She waited again.

“It is open source,” I added.

Marit kept rolling. “And what do people use it for?”

“Changing websites.”

“All right.”

We tied the cable and carried it to the communal pile.

The equipment van left. The boot’s owner had not appeared. Registration came down. The field lost its final wall.

For a while, the remaining volunteers stood with nothing obvious to do.

Then people hugged, exchanged numbers they already had online, promised visits, discovered missing bags, and left.

I walked toward the road with my backpack, the empty bucket and Renske’s folded map in my pocket.

The road had seemed narrow when thousands of people arrived. With the traffic gone, it looked unnecessarily wide.

<p class="scene-break">&#42; &#42; &#42;</p>

The shuttle to Almere carried nine volunteers, fourteen pieces of luggage, three desktop computers, one rolled banner and the red boot.

The driver had placed the boot on the dashboard. Every time the bus turned, it slid toward the windscreen and was caught by a plastic saint attached with suction cups.

Nobody claimed it.

I sat beside Eva. She slept before we reached the main road, head against the window, waking only when the bus crossed a bump large enough to threaten her teeth. Across the aisle, two Germans argued about whether either of them had photographed the storm. Their film would not be developed until later.

At Almere station, the group separated according to tickets, destinations and how much equipment each person could carry without help.

Eva took a train west. Spook disappeared with the Germans. I boarded south with the bucket between my feet.

The train was clean in a way that felt hostile. Seats remained in rows. Doors opened when expected. Nobody had taped a cable across anything.

I took the folded site map from my pocket. The ink of Renske’s number had blurred where the paper had become damp. I could still read it.

I put it back.

Outside, the polder passed in long horizontal layers: water, road, fields, sky. The campsite vanished behind trees before the train reached speed.

A man across from me read a newspaper. HIP appeared in a small article near the bottom of one page. The headline referred to hackers gathering in the woods. The photograph showed a row of tents and three men looking at a screen. The article mentioned computer security, encryption, pirate radio and concern from authorities. It did not mention toilets, food, the child’s boot, the storm roof, the Danish participant, the people who had spent three days explaining the same network settings, or the woman who had brought me soup when my knee swelled.

The man noticed me reading over the paper.

“Were you there?” he asked, folding the paper slightly so he could see me over it.

“Yes.”

“With the hackers?”

“I was one of them.”

He looked back at the photograph. “The article says a great deal about what they believe. What do they actually do there?”

I considered the possible answers. “Mostly carry things,” I said.

He laughed politely and returned to the article.

At home, my room smelled closed. Books and clothes remained where I had left them. The bed was made. I had forgotten doing it.

I put the bucket in the shower. I unpacked damp clothes, cables that did not belong to me and the folded site map. My answering machine held two messages from work, one from Anke and none from Renske.

I called Anke first.

“Anything happen?” she asked.

“A lot.”

“Are you safe?”

“Yes.”

“Then tell me later. I’m cooking.”

There were children in the background again. This time I knew they belonged to a neighbour she was helping, but only because she had explained it during an earlier call.

I dialled Renske’s number and stopped before the final digit.

It was late. She had work. Calling immediately might appear desperate. Waiting might appear indifferent. I had no model for the correct delay.

I put down the receiver.

Then I turned on the computer.

The modem dialled. Tones became noise, then a carrier. Mail began arriving. Messages accumulated from people who had reached home before me. Someone had posted photographs. Someone wanted the exact peg colours. Someone had found the missing owner of a sleeping bag. The reconstructed PGP source had more mirrors. The American event had sent a report. A participant from Budapest wanted the notes from the telephone talk. Koen had written one line:

```
next thursday? same room
```

On IRC, the channel filled as I watched.

Handles appeared from Amsterdam, London, Hamburg, Copenhagen, Warsaw, New York and student rooms close enough to reach by bicycle. People resumed arguments interrupted by packing. Someone asked where Renske had gone. She answered before I could.

```
<Renske> home. clean. suspicious condition.
```

I typed a greeting and deleted it.

Typed another.

Deleted that too.

She sent me a private message.

```
<Renske> did the bucket make it?
```

```
<Pvos> yes
```

```
<Renske> good. I was worried.
```

I could not tell whether she meant the bucket.

I called Renske.

She answered with “Nothing happened,” before I could speak.

“Good,” I said.

We talked for an hour.
