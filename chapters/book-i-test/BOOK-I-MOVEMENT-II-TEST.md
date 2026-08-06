# Book I — Movement II test draft

**Fourth diagnostic prose pass. Provisional. 9/11 ending and movement seam revised; biographical firewall intentionally suspended.**
# Back at the architect’s desk — August 1997

*Netvorm office — Raster maintenance after HIP’97.*

The image disappeared when the editor changed the title because the title was also the filename.

Nobody had intended this. The first customer had wanted readable addresses, the second had wanted titles to update automatically, and somebody had connected the two requests by using the title to name the stored image. By the time I returned from HIP, three layers of the platform depended on the mistake.

The bug report lay on my keyboard beneath a note in thick blue marker.

**WELCOME BACK, HACKER.**

Bram had added a drawing of a bucket.

I took off my coat, hung it over the chair and started tracing the image through the system. The office occupied two rooms above a shop. The front room contained sales, administration and a table intended for meetings. The back room contained development, two desks, three computers and a cupboard that no longer closed because it held manuals for software we had stopped using.

The field at HIP had taken three days to build and one morning to remove. Here the system remained exactly where I had left it, including the part that was wrong.


Bram arrived at half past nine carrying coffee and a folder from a customer demonstration.

“How was the criminal conspiracy?” he asked.

“Wet.”

“I saw the article. There were tents.”

“There were also toilets, but they did not photograph those.”

“Probably an editorial decision.” He put one coffee beside my keyboard. “Did you meet anyone useful?”

I looked at him.

“For work,” he added. “I’m not asking whether you made friends.”

“PGP was released.”

“Can we sell it?”

“No.”

“Then our director will be disappointed.”

“He already asked.”

Bram opened the customer folder and began explaining a meeting scheduled for Thursday. The customer wanted to add local news, municipal announcements and photographs without asking its technical department for every change. They had described this as a request for more page layouts.

“You should come,” Bram said. “They trust you when you explain the architecture.”

“They don’t understand the architecture.”

“That has never prevented trust.”

“I’m fixing the image bug.”

“Good. Thursday is three days away.”

He stayed while I showed him what had happened. I explained the naming path, the original customer request and the reason changing the title caused the old filename to become unreachable. Bram listened until I reached the part where I intended to separate display names from resource identifiers.

“So the picture will remain when they change the title.”

“Yes.”

“And the old pages?”

“They’ll keep working. I’ll add a migration when the item is saved.”

“That is the sentence I need for Thursday.”

“You asked how it worked.”

“I asked because I needed to know which part of how it works matters to them.” He closed the folder. “You always explain the whole bridge. Most people only want to know whether they can cross it without falling into the river.”

I had spent the weekend among people who wanted to know the bridge, the river, the source code of the toll gate and whether the road authority had a lawful right to exist. The office felt smaller than it had before.

It did not feel false.

At eleven the director called us into the front room. He had received three new enquiries after the latest grant announcement. One was from a regional broadcaster, one from a public-information project and one from a company that planned to put Internet terminals beside motorways.

“People will pay at the terminal with a bank card,” he said. “They can check local information, hotels, traffic, restaurants. Perhaps email later. The important thing is that it is public, visible and new.”

“What operating system?” I asked.

He looked at the proposal.

“It says integrated terminal platform.”

“That is not an operating system.”

“It is what the supplier calls it.”

Bram picked up the paper before I could ask the next question.

The director moved to the grant schedule. The public programme would fund continued development of the open core, but the deliverables had to be described in terms the programme recognized: reusable components, regional innovation, public access, employment. The proprietary editorial layer would remain the product customers bought. The core beneath it would remain open because I had insisted on it when I joined.

The director still regarded this as one of my more expensive preferences.

“We should reconsider how much we publish,” he said. “If the motorway project works, competitors could use the same foundation.”

“They can already use it.”

“I know. That is the concern.”

“They cannot use our customer layer.”

“They can build one.”

“Yes.”

He waited for the rest of the argument. I had made it before, but not in a form he found persuasive.

“The core has value because other people can inspect and use it,” I said. “That gives us users we did not have to sell to and people who find faults we did not know existed. It also means the system survives if this company stops maintaining it.”

The director smiled. “You always include our death in the product plan.”

“Organizations stop. Code doesn’t have to stop with them.”

Bram shifted in his chair. He could hear what I had not intended: I trusted the source code more than the company paying for it.

The director heard it too, but he did not become angry. “The company is not planning to stop.”

“I know.”

“Good. Then make the argument without burying us first.”

After the meeting, Bram returned the proposal to my desk.

“He likes you,” he said.

“I didn’t say anything personal.”

“That is not the condition for a conversation to become personal.”

I opened the image code again. The problem had become larger while I was away, but it still had edges. The title could change. The identifier could remain. Existing pages could be migrated when touched. I knew where to put the boundary.

At lunch I checked my email.

Renske had written the night before. She had slept fourteen hours, gone to work, discovered mud in a pocket and spent Monday answering questions from people who thought HIP had been either a trade fair or a paramilitary exercise. She asked whether my knee still belonged to me and whether I was free on Friday.

I read the message twice before replying.

I wrote that the swelling was smaller, the bucket was in my shower, and Friday was possible after seven unless the motorway terminal had become urgent.

Then I deleted the last clause. It sounded as though I expected her to understand a project I had not explained.

I wrote it again with an explanation, which became three paragraphs about terminals, public information and the difficulty of securing a browser against its own operating system.

I deleted those too.

Finally I sent:

> Friday after seven. The leg still bends badly but remains attached.

Her reply arrived near the end of the afternoon.

> Good. Mine too.

I did not know which part of my message she was answering.

Before going home, I changed the title three times and reloaded the page. The image stayed where it was.

* * *
# The public terminal — 1998

*Motorway restaurant — security review of a locked public web terminal.*

The terminal stood in the corner of a motorway restaurant between a cigarette machine and a rack of tourist brochures.

It was taller than I expected. The screen sat behind thick glass. A metal keyboard had keys designed to survive fingers, coins and anger. The card reader occupied a separate block beneath it. A small printer inside the cabinet produced directions, hotel addresses and receipts on paper that curled as it emerged.

The manufacturer had painted the whole thing blue and grey, colours intended to imply both technology and public property.

Our website appeared inside a browser without menus, address bar or visible controls. Large buttons led to traffic, weather, accommodation, local news and municipal information. The browser launched automatically when the machine started. A watchdog process reopened it if it closed.

The supplier called this locked down.

I called it a browser with furniture removed.

The first fault came from a customer page containing several frames inside one another. The page was ugly but valid enough to load. On the fourth nested frame, the browser stopped drawing. The watchdog noticed that it had stopped responding and restarted it.

For less than a second, the desktop appeared.

I saw it during testing at the supplier’s workshop and asked them to run the page again.

The engineer beside me sighed. “The content is broken.”

“It is public content.”

“We can reject it.”

“You would have to know it is broken before displaying it.”

“The browser restarts. The user loses a minute.”

“Show me the restart again.”

This time I pressed one of the metal keys while the desktop was visible. A system window remained after the browser returned. The engineer stopped sighing.

We did not continue in front of the workshop staff.

I called Koen that evening. He listened to my description, asked what version of the operating system it used and said he would come the next morning if I paid for the train.

“You have a job,” I said.

“I have a job that will remain when I return.”

“Probably.”

“That is enough employment security for one day.”

Spook came because Koen told him there was a public machine designed to prevent people doing interesting things. He brought no fixed expertise and three floppy disks containing utilities he had collected for reasons he did not explain. Bram came because the supplier had already begun using the word *liability* and somebody needed to stop a technical demonstration becoming a public accusation.

The workshop manager met us beside the terminal.

“How many people did you bring?”

“Three,” I said.

“I can see that.”

“Then the answer was available.”

Bram stepped in before the manager had to decide whether I was joking. He introduced everyone without assigning roles. Koen had administered several kinds of Unix and had recently been forced to understand desktop machines for work. Spook had spent the train journey describing three unrelated ways software could mistake a local user for a trusted operator. Neither description became a title.

We began with the nested page.

The browser froze. The watchdog killed it. The desktop appeared. Koen pressed keys at different points in the restart and found that one system dialogue could survive the browser returning. Spook discovered that the printer spool remained reachable from the same dialogue. I found that the local content cache used ordinary files with names derived from addresses.

None of these facts alone gave a public user much power. Together they produced a machine whose intended boundary existed only while every component behaved as expected.

Koen sat on the floor in front of the cabinet, reading the labels on cables that disappeared through a hole in the back.

“Where does the card reader go?” he asked.

The supplier’s engineer pointed at a separate controller.

“And the printer?”

“Local serial connection.”

“And maintenance?”

“Internal network. Restricted.”

“Restricted how?”

The engineer began to answer, stopped, and looked at the workshop manager.

Bram suggested coffee.

We spent the next hour establishing limits rather than crossing them. The printer could be made to print information the browser was not meant to display, but we did not test whether it could reach payment data. The maintenance network existed, but nobody opened it for us. The browser could be escaped, but we did not explore the rest of the company’s systems from the terminal.

Spook drew the composed system on a whiteboard: browser, watchdog, operating system, printer, card controller, maintenance network. He added arrows until the workshop manager asked whether every arrow was necessary.

“Probably not,” Spook said. “That is why we are checking them instead of assuming.”

The engineer defended the individual components. The browser was configured according to the vendor guidance. The watchdog restarted it. The payment controller was certified. The printer exposed only local functions. Maintenance used a private network.

“All of that can be true,” I said. “The terminal is the thing made from them.”

The workshop manager looked at the diagram for a long time.

“What do you recommend?”

This was the point where the old group would have argued about who had found what and whether the best route should remain secret. Instead we made a list.

Do not expose the desktop during restart. Run the browser with an account that could not reach maintenance functions. Separate the printer path. Treat content as hostile even when it came from paying customers. Add a physical maintenance procedure that did not depend on a public keyboard. Test the complete terminal, not only the certified parts.

Koen insisted that the recommendation include a way to recover a broken machine without sending an engineer two hundred kilometres. The supplier insisted remote maintenance was essential. They argued for twenty minutes and produced a better separation than either had proposed first.

Bram wrote the client-facing summary.

He did not say *any teenager can escape the shell*. He wrote that a combination of valid web content and restart behaviour could expose functions outside the intended public interface. The sentence made the workshop manager less defensive without making the problem smaller.

When we finished, the terminal displayed traffic information again. A truck driver entered, pushed several buttons and printed directions to a hotel. He did not know that four people had spent a morning deciding which parts of the machine he was allowed to touch.

Outside, Koen lit a cigarette beneath a sign prohibiting smoking near the entrance.

“That was almost respectable,” he said.

“You were sitting on the floor.”

“I respect floors.”

Spook asked whether the supplier would pay us.

“They pay the company,” I said.

“Which company?”

“The one I work for.”

“Then you owe me lunch.”

I paid for lunch. Netvorm later used the terminal review in demonstrations as evidence that our system had been tested by hackers.

The story became cleaner each time it was told. In the final version, we had attacked the terminal, discovered a serious flaw and responsibly saved the project. The nested customer page, the coffee, the workshop manager’s caution and the supplier engineer’s useful objections disappeared.

Koen kept the train receipt for six months and forgot to give it to anyone.

* * *
# Company by invoice — 1998

*Chamber of Commerce and Netvorm administration — conversion of unpaid employment into invoiced work.*

I created my first company because a form had been missing for four months.

Netvorm had agreed to pay me a staged architecture fee for designing and building the open core. The money came from a government programme intended to produce reusable software and employment. The total was ninety-six thousand guilders, paid over two and a half years if the project continued to meet its milestones.

The agreement existed. The work existed. The first payment did not.

Every time I asked, the director discovered which part of the administration had not happened. Human resources needed a contract. The grant administrator needed an invoice. The accountant said employees did not send invoices. The director said I was not exactly an employee for this part of the work. Someone prepared a contract and sent it to the wrong office. That office returned it after the person responsible went on holiday.

Nobody refused to pay me. The organization simply failed to become the organization required to do it.

Renske listened to this explanation over dinner until the waiter removed our plates.

“So you have been doing the work since last year,” she said, “and everybody agrees you should be paid, but they cannot decide what you are while paying you.”

“They know what I do.”

“Knowing what you do is the part they agree on. They still haven’t decided what you are to them.”

“I could send an invoice if I had a company.”

“Do you want a company?”

“No.”

“Would it solve the problem?”

“Yes.”

“Then you are going to have a company by Thursday.”

The Chamber of Commerce office contained plastic chairs, numbered tickets and shelves of brochures explaining enterprise in a tone of restrained national encouragement. I filled in a form with my name, address, activities and expected turnover. The woman behind the desk asked what the company did.

“Software architecture.”

“What kind?”

“An open-source content-management system for the Web.”

She paused with her pen above a box.

“Computer services?”

“Yes.”

“Do you have employees?”

“No.”

“Business premises?”

“My room.”

“Inventory?”

“A computer.”

She selected several categories and asked what trading name I wanted. I had not prepared one. Using my own name seemed less dishonest than inventing an organization on the spot, so the company became **Pieter Vos Software**.

The document made it real enough to invoice.

I bought an invoice book, opened a separate bank account and asked an accountant how much of each payment belonged to tax. He explained provisional assessments, value-added tax, expenses and the danger of spending money because it appeared in an account.

I understood less after the explanation than before, but I wrote down the percentages.

Netvorm received my first invoice with visible relief. Accounts payable could process a supplier. The director signed it. The grant administrator attached it to a milestone report. A week later, money arrived.

For an hour I was richer than I had ever been.

Then I moved most of it into separate accounts for tax, future months and costs associated with the project. The numbers remained large but stopped feeling spendable. They were allocated before I touched them.

Renske came to my room that evening. I showed her the balances on the screen.

“Is that all yours?” she asked.

“Legally, for the moment.”

“That is an alarming answer.”

I explained the tax reserve, the months of unpaid work, the staged schedule and the amount the project would need if Netvorm delayed again. She sat on the edge of the bed while I divided the total into categories.

When I finished, roughly thirty-two thousand guilders remained outside the amount I believed the architecture work would consume.

“What is that part?” she asked.

“I don’t know yet.”

“Tax?”

“No.”

“Company costs?”

“Not currently.”

“Then it is money.”

The word sounded irresponsible.

“It may be needed later.”

“Everything may be needed later.”

I created another savings account and moved the amount there. I told the director what I had done because the payment had come through the project and I did not want a later disagreement about its purpose. He said the fee was mine once paid, provided I delivered the architecture.

The accountant said the same thing in more expensive language.

I did not think of the new account as wealth. It was distance from the next administrative failure.

The one-person company remained a tool. It sent one invoice each stage, paid one accountant and owned no ambition of its own.

I expected to close it when the project ended.

* * *
# The company fails — 1999

*Netvorm office and customer calls — operational collapse before formal bankruptcy.*

Netvorm did not announce its death.

It stopped completing sentences.

A payment expected on Friday would arrive after the weekend. A customer contract was nearly signed. The grant administrator needed one clarification. Salaries were delayed because a bank transfer had been entered incorrectly. The director was in a meeting with people who could solve the immediate problem.

Each explanation described a future in which the company still existed.

The first customer called me at home on a Tuesday evening.

Their website was still online. They could open the editor, change text and press publish. Nothing new appeared on the public site. They had called the office and heard only the answering machine.

“I no longer work evenings for them,” I said.

The technical contact waited. “Can you make it publish?”

I knew where the failure would probably be.

“That part of the system belongs to Netvorm.”

“We bought the system from Netvorm.”

“I know.”

“Who do we call?”

I gave him the director’s mobile number. He had already tried it.

I went to the office the next morning. Bram sat at the meeting table with three unopened envelopes and a telephone that had stopped ringing because callers had begun trying our home numbers instead. The development machines in the back room were off.

“Where is everyone?” I asked.

“Two people went home. One is with the accountant. The director is at the bank.”

“Publishing is down for Veldhuis.”

“Yes. Email is down here.”

I turned on my machine.

Bram watched it check the disk. “Before you begin, who are you doing this for?”

“The customer.”

“They do not have a contract with you.”

“They have a broken site.”

“I heard that part.” He pushed one of the envelopes away. “I’m asking who answers the next call after you fix it.”

I logged in to the shared system.

Netvorm ran one installation for many customers. Raster, the open core, stored and published their content. Above it sat several commercial modules: the editor, workflow, scheduling and the pieces that made the whole thing look like a product rather than a collection of useful machinery. Customers shared the server but had separate sites, users and agreements.

The publishing queue had stopped because a process had filled its temporary directory. I cleared it, restarted the worker and watched three days of changes begin moving through the system.

I called the customer. Then I wrote down what I had done and placed the note beside the envelopes.

By afternoon, two more customers had called.

The director returned from the bank without money. He closed the door to the front room, which did not prevent us hearing his side of several telephone calls. The accountant arrived. A lawyer followed. People began using the word *bankruptcy* as a possible outcome rather than a description.

I asked whether the next architecture payment would be made.

The director looked at me as though I had asked about the weather during a fire.

“I don’t know.”

The last two payments never arrived.

For the next week, Netvorm existed in overlapping states. Customers still had contracts. Staff still had keys. The shared server still answered. The grant programme still expected reports. The bank controlled some payments. The director could authorize work but not create money. Nobody could tell me whether fixing a fault preserved the estate’s value or performed unpaid work for a company that had already ended.

The shared system remained online because switching it off would have destroyed the customers’ sites and most of what anyone might still sell. Nobody staffed support. Nobody planned releases. I helped keep the server running because I knew it and because each failure arrived with a person on the telephone.

Raster simplified one part of the problem. Its licence did not change when the company failed. The source repository existed outside the office systems because I had insisted on public access. We could install it elsewhere.

The commercial modules were different. The customers had paid to use them, but payment had not made the code ours. Their licences belonged to contracts now caught inside the bankruptcy.

At first there was no *we*.

There was Pieter Vos Software, an invoice account, a room, one computer and several people asking whether somebody could keep their sites alive.

I explained this to Koen at the old Thursday table. He was opening a packet of biscuits with a screwdriver because Marit had forbidden him to use the bread knife.

“So we put Raster on another server,” he said. “Move the customers who want to come. Replace the closed parts while they are still working.”

“That is roughly it.”

“And the exact part?”

“Money, permission, support, contracts, the bankruptcy administrator and the fact that none of us knows how long the old server remains available.”

“Good. I was worried there might be a difficult bit.”

I asked him to join.

He said yes, then spent the next hour discovering questions he had skipped. What happened to his job. Whether we could pay him anything. Whether debts belonged to all owners. Whether I could sell the company because the legal name was mine. Marit wrote the questions down when we began answering them twice.

Sander took six days.

He had worked on parts of the old system and could hold several architectural possibilities in his head long after everyone else had misplaced the original problem. Travel required planning, and some buildings treated his body as an afterthought. None of that explained why I wanted him in the company, though it affected what joining would cost him.

I visited him at home with papers I had printed too early.

“How many hours?” he asked.

“I don’t know.”

“And pay?”

“I cannot promise regular pay.”

“Then this is not an offer of work.”

“It is ownership and work, if we find enough.”

“Ownership of what?”

“A company with some customers, an open core, no office and uncertain rights to everything people currently think of as the product.”

He read the first page, then set it down. “You have made uncertainty very concrete.”

“I thought that was better.”

“It is better than hiding it. It is not the same as making it attractive.”

Six days later he called and asked whether ownership included the right to disagree with the architecture.

“Yes.”

“And what happens when we disagree?”

“I don’t know yet.”

“Good,” he said. “Leave that answer in. The rest keeps pretending we have already agreed to a company.”

He joined.

Bram did not answer for nearly two weeks. He had a partner, regular expenses and salary Netvorm already owed him. He continued helping customers while saying he had not decided whether this meant he worked with us. On the fifth day he took a support call from my room, stayed for dinner and left with two customer folders. On the ninth he asked for the bank statements. On the twelfth he said his partner wanted to know whether we possessed a business plan or only a rescue operation.

“What did you tell her?” I asked.

“That I could show her three customers, two unpaid invoices and a server we did not own. She said that was not a plan.” He moved one of the folders away from his coffee. “I said it was more than we had on Monday.”

He joined on the condition that we stop referring to conversations as contracts until somebody had signed something.

We used Pieter Vos Software because it already existed and changing it would have cost time we did not have. The name on the invoices was mine. The work behind it was not.

Customers followed unevenly. Some stayed with the estate because their sites still worked. Some left for larger suppliers. A few technical contacts called me directly because I had trained them and knew which parts could be moved. Every decision required permission from people who had become difficult to locate.

The first invoice went out under my name and included work by all four of us.

The first payment arrived on a Thursday.

Koen brought beer. Bram brought food. Sander brought a list of functions the replacement editor still lacked. I had put aside the tax before they arrived.

We drank what remained.

* * *
# The first replacement — 1999

*Customer meeting and Pieter’s living room — migration from the bankrupt company’s platform.*

The first customer to move did not think of itself as leaving Netvorm.

Its technical manager called and asked when we would take over support for the existing system. The shared server was still running. Editors could still log in. The bankrupt company’s answering machine still thanked callers for their message.

“We can support Raster,” I said.

“And the rest?”

“The editor and workflow modules are not ours.”

“We already bought them.”

“You bought the right to use them from Netvorm.”

“Yes.”

“That right is now being administered by somebody who does not maintain software.”

There was a pause.

“So what are you proposing?”

“A new shared server. We move your content and users. Raster continues. The commercial modules come with you temporarily if the bankruptcy administrator agrees. We replace them while you are using them.”

“Will anybody notice?”

“Yes.”

He asked for a meeting.

We arrived with four people because we did not yet know how to appear as a company. Bram wore a jacket. Koen did not. Sander brought diagrams. Raster was still online, its source still available and its installations still running. I assumed this made continuity self-evident.

The customer’s meeting room contained the head of communications, the technical manager and a purchasing officer whose first question concerned their original licence.

Bram answered. The customer had paid Netvorm for the commercial modules. The bankruptcy administrator was willing to let those modules continue on a replacement installation if the customer paid the estate for an extension. We would install them only for that customer, keep them working and replace them under a new agreement.

The purchasing officer asked whether this meant paying twice.

“For a while, yes,” Bram said. “The first payment bought you the right to use the modules. It did not buy a company that can still answer the telephone. The administrator can let us move what you already use. We keep it running, and meanwhile we replace it. That is the part you would be paying us for.”

I would have said yes.

The customer had several weeks to decide. Their site remained online while lawyers, the administrator and three sets of invoices established who was allowed to move what. During that time we built the replacement server with Raster underneath and the licensed modules isolated above it.

The first migration failed on images whose identifiers had once been generated from titles. The second failed on users who belonged to more than one customer site. Koen wrote import scripts. Sander changed the replacement editor so it could tolerate old states rather than forcing every customer through a perfect conversion before launch.

At the next demonstration, the communications manager asked about scheduled publication.

“We can keep the old scheduler for the first release,” Sander said. “The new one will replace it after we have mapped the exceptions.”

“And approval?”

“We need to know who actually approves what.”

“One person.”

Bram opened the notes from the earlier meeting. “Except when she is away, when there is an emergency, and when the director sends something directly.”

The communications manager smiled. “There are more.”

The meeting became a description of work. Who prepared the weekly bulletin. Who could publish a closure notice. Who changed a page when the person with the password was ill. The old modules had encoded only part of this and left the rest in telephone calls and remembered exceptions.

We agreed to preserve scheduling first and rebuild approval later. The temporary commercial modules gave us enough time to do that without asking the customer to stop publishing while we learned their organization.

We worked from my living room.

The first weeks were mostly copying, checking and discovering dependencies people had stopped remembering. The new server had to behave enough like the old one that the customer could continue on Monday while we replaced it underneath them.

Renske saw less of me.

She was working for a media and community organization whose deadlines did not move when our customer called. We met late, usually in my room after everyone else had gone. She moved printouts from the bed and told me about people whose names I kept confusing because I knew them only through her stories.

One evening she arrived while Sander and I were still arguing about publication states.

“You said ten minutes,” she said from the doorway.

“I thought it would be.”

Sander looked at the screen. “It has been forty-three.”

Renske put her coat back on.

“I can stop now,” I said.

“You could have stopped ten minutes ago.”

“I did not know it would take longer.”

“That is what *longer* usually means.”

She left before I found an answer that improved the evening.

The next day I went to her office at lunchtime. I had never visited before. Posters, newsletters and half-packed boxes occupied the corridor. Two people asked her questions while she walked between rooms. She was in a meeting and did not come out for twenty minutes.

“I should have stopped,” I said when she appeared.

“Yes.”

“I came here.”

“I can see that.” She looked back toward the meeting room. “I have half an hour.”

We bought sandwiches. She told me about a local media project whose funding had changed after they had already promised work to three neighbourhood groups. I asked whether the problem was the publishing system. She stared at me until I understood that this was not a promising first question.

“No,” she said. “Though it will become one if the funding problem survives long enough.”

I listened. I got one name wrong. She corrected me and continued.

The customer’s replacement server went live on a Sunday night.

At six on Monday morning, the weekly bulletin appeared. At nine, the technical manager called to say nobody had noticed the move.

At eleven, the communications manager reported that the old approval screen looked different.

It did. We added it to the list.

* * *
# Four computers in the living room — 1999

*Pieter’s living room — shared-company workday and Raster architecture dispute.*

The company began work each day when the second person arrived.

The first person was always me because the office was my living room.

Four desktop computers and four CRT monitors occupied the large table. They did not fit. Two monitors faced the wall at angles that forced their users to sit sideways. The fourth computer stood beneath the table and collected dust, crumbs and the occasional kicked cable.

There was one telephone line for calls and another for the modem. When both were in use, nobody could reach us and nobody inside could reach the Internet without asking whose connection mattered more.

Niels had first come for an evening because Koen had asked him to explain why our VAT total differed from the amount in the bank account. He found three causes, stayed for pizza and returned the next week to see whether we had corrected them. By the time anyone asked whether he was joining, he had already argued with two customers about purchase-order numbers and spent a Saturday reconstructing expenses from pockets and envelopes.

“I have other work,” he said.

“You also have our filing cabinet,” Koen said.

“It is a cardboard box.”

“Then you see why we need you.”

Niels did not answer that night. A week later he asked for the same ownership agreement as everyone else and added a clause requiring two signatures for transfers above an amount he chose after looking at the balance.

On the morning the branch argument began, Koen brought six cheese rolls and one apple.

“Breakfast,” he said.

“For five people?”

“The apple is divisible.”

Niels arrived behind him carrying the post.

“Veldhuis paid,” he said.

Koen raised both hands.

“Half.”

Koen lowered them.

“They deducted the disputed maintenance hours.”

“They agreed we worked them,” I said.

Niels placed the statement on my keyboard. “They did not agree to transfer money for them. Keep the categories separate until the bank confuses them.”

Koen looked at the deduction. “No ticket, no service.”

“There was a ticket,” Niels said. “That is why we can dispute it.”

Koen raised both hands again, though less far.

Sander came at ten. The bus route to my building required a transfer at a stop with no shelter and a kerb that was unreliable on a good day. He arrived wet, angry at the municipality and carrying a folder thick enough to change whatever plans the rest of us had made.

Bram came last after visiting a customer whose office connection had slowed. The website had not. Their manager had already blamed it in a meeting, so Bram had spent the morning helping him retreat without saying so.

By eleven, the room contained five owners, four computers, seven open customer problems and no place to put the coffee pot.

We worked.

Koen fixed deployment scripts and answered support calls as though each machine had chosen its fault to irritate him personally. Sander built the replacement editor. Bram returned from customers with requirements that often began as stories. Niels sent invoices, corrected promises and learned enough of the system to distinguish a software fault from a reason not to pay.

I changed Raster.

At one, Bram began cooking onions because the rolls were gone and nobody had planned lunch. He shouted from the kitchen.

“They have six editors and one approver. Except the approver is away two days a week, and then the communications manager wants someone else to publish without becoming the approver forever.”

“Temporary delegation,” I said.

“How much?”

“I need to design it.”

“They need a number today.”

“Then the number will be wrong.”

“All estimates are wrong. Some still fit in proposals.”

Niels looked up. “This explains more than you intended.”

Renske arrived while Bram was dividing pasta among six plates. We had planned to spend the afternoon together. I had remembered the plan and failed to reserve any space in which it could happen.

She stood in the doorway holding a book.

“Am I early?”

“No,” I said.

Koen checked the clock. “For which event?”

I moved printouts from the sofa. “We can go after lunch.”

Renske looked at the monitors, then at me. “You said one customer problem.”

“That one is finished.”

“How many new ones arrived?”

“Different ones.”

Bram handed her a plate. She accepted it and sat because refusing food would not have removed the company from my living room.

After lunch, Sander opened his folder.

The current editor treated a document as one thing with one current state. People changed it, previewed it and published it. Sander wanted every editor to work in a separate workspace. Unfinished changes would remain isolated until someone merged them into the public site. Two people could alter different parts at once. Conflicts would become visible instead of being settled by whoever saved last.

He had built a demonstration.

On the screen, he created two versions of the same site. In one, he changed the home-page title. In the other, he replaced an image. The system combined them. When he changed the title differently in both versions, it stopped and asked which should survive.

Koen leaned over his shoulder. “That would have saved the museum campaign.”

“It would have saved six things,” Sander said. “And it is not only campaigns. Preview is already a private branch. Approval is a merge that we currently pretend is a button. Rollback is selecting an older state. We keep implementing pieces of this because the core insists there can be only one present.”

Bram carried plates to the kitchen. “The customer who asked for delegation thinks preview is the small window beside the editor. You are proposing to teach him source control.”

“I am proposing that the system stop hiding what his organization already does.”

Niels asked how much more storage it required.

Sander answered, then continued through links, history and permissions before I asked. He had thought beyond the demonstration. This was not a feature attached to Raster. It was another premise for Raster.

I asked what a link pointed to when a page existed in three workspaces. What happened when a template changed beneath an old branch. Whether permissions belonged to the item or the workspace. How long history remained. Each answer made the proposal stronger and the core heavier.

“We should not put this underneath everything,” I said.

Sander turned from the screen. “That is different from saying it does not work.”

“It works.”

“Then explain the boundary you are protecting.”

“I want one canonical published state. Workspaces can exist above it for customers who need them.”

“That means every workspace feature will have to fight the core. You are not avoiding complexity. You are choosing where I am allowed to put it.”

Koen said, “Can we call the branches alternate dimensions? It may improve the sales material.”

Nobody laughed.

Sander spoke for several minutes without stopping. He moved from campaign work to translation, staging, rollback and concurrent editing, tracing the same concept through each problem. I interrupted twice. The second time he raised one hand and continued until he had reached the end.

I could see the system he described. I could also see every small future change acquiring questions about identity, conflict and merge whether the customer needed them or not.

“The core stays single-state,” I said. “We can keep the prototype and build an optional layer.”

Sander looked at the screen rather than at me.

“You decided before I finished.”

“No.”

“You had objections before I finished.”

“That is not the same.”

“It is from this side of the table.”

He closed the demonstration. One sheet slipped from the folder. Renske picked it up and handed it to him. He thanked her, packed more slowly than usual and left before Bram could manufacture another task for him.

Niels took the plates to the kitchen. Koen reopened a support ticket and typed loudly enough to make clear that he was not neutral, though about what remained uncertain.

Renske put on her coat.

“I said we could go,” I told her.

“You also said after lunch.”

“It is still after lunch.”

She looked toward the door Sander had closed. “I did not come here to referee your company.”

“I did not ask you to.”

“No. You forgot I had come at all.”

We walked because the afternoon had not left room for the plan we had made. She was quiet for several streets.

“He thought you had decided before he showed it,” she said.

“I had not.”

“I know.”

“Then why say it?”

“Because that is what happened to him in the room. I don’t know what happened in your head.” She stepped around a bicycle chained across the pavement. “Also, I am still angry about today, so perhaps ask someone else what it means.”

The next morning I went to Sander’s house.

He left me in the hallway while he finished a telephone call. When he returned, I began with the architecture and saw him lose patience before the second sentence.

“I do not want branches in the core,” I said. “I also do not want you to stop bringing me things.”

“Those are not independent decisions.”

“I know.”

“Do you?”

“Not in the way you mean.”

He let me in.

We spent the morning on delegation. The branch prototype remained on his machine. We extracted a small history mechanism from it, argued about names and did not settle what authority over Raster should mean inside a company we all owned.

The following evening I found Renske’s book beneath two manuals and a customer folder. I cycled it to her office.

She had already borrowed another copy.

* * *
# Inside the bank — 1999

*Former De Nederlandsche Bank building, Enschede — first separate office beside the hosting company.*

We moved out of my living room because the fifth monitor would not fit.

The office was inside the former building of De Nederlandsche Bank. Our hosting friends occupied the secure parts: rooms built around controlled access, reinforced walls and the assumption that whatever entered should be difficult to remove without permission. Their servers stood where money had once required protection.

Our room had protected nothing.

It was leftover space behind a corridor, past a door that looked private and up a short flight of stairs that excluded Sander until a different route was found through the loading area. Visitors entered through reception, crossed part of another company, passed a locked door and then usually called us because the final corridor appeared to lead only to storage.

The rent was low.

Ivo showed us the room with the pride of someone offering a useful imperfection.

“You get two power groups,” he said. “Network from our side. Heating works when the building believes in winter. The window does not open.”

“Why not?” Koen asked.

“Security.”

“It faces a roof nobody can reach.”

“Then it is very secure.”

The hosting company belonged to Ivo and three others. They had come from the same broad hacker culture but built a different institution from ours. Physical access mattered to them. Power paths, cooling, fire doors, keys, tapes, upstream connections and which customer was allowed into which room mattered. Their systems had weight and temperature.

We had hosted customer sites with them before moving in. Afterward, the machines stopped being distant services and became boxes we passed on the way to lunch.

The move gave the company hours without anyone declaring them. People arrived in the morning because the office was no longer where I slept. They left more often in the evening because going home now required a decision. We still worked late, but the work had a door that could be locked behind us.

Renske helped carry boxes and appeared relieved when my living room re-emerged beneath the equipment.

“I had forgotten the table was made of wood,” she said.

“It remains a table.”

“It has been a network topology for a year.”

The first week, everybody chose a desk and then ignored the choice. Koen worked wherever a machine was free. Bram needed the telephone and sat near the door because lost clients found him first. Niels placed invoices in a filing cabinet and labelled the drawers. Sander arranged his desk so he could reach every cable without asking someone to move a chair.

Ivo invited us to lunch downstairs with the hosting company.

Lunch became the place where the two businesses overlapped without merging. They discussed failed disks, unusual traffic, power and the price of connectivity. We discussed editors, browsers and customers who wanted their organizational chart reproduced as navigation. Sometimes the same client existed in both stories and sounded like two different companies.

One afternoon, a delivery arrived containing twelve rack servers for a hosting customer none of us had heard of. The boxes filled the loading area. The customer’s logo showed a globe surrounded by arrows.

“What do they do?” I asked.

“Internet infrastructure,” Ivo said.

“That is not an activity.”

“It is what they put on the order.”

“Do they have users?”

“They have twelve servers.”

He would not tell me more. Customer privacy did not disappear because we ate soup together.

The machines were installed over two days. Their fans joined the sound behind the secure doors. For several weeks, almost no traffic crossed their ports.

When I asked Ivo about it, he said new services sometimes took time to launch.

“They are paying,” he added. “That is currently their most important protocol.”

The old bank changed our status in ways the room itself did not justify. Customers heard *secure hosting in the former central-bank building* and imagined infrastructure larger than five owners in an awkward room. A prospective client visited, became lost twice, then relaxed when they saw the access control and server rooms.

Bram noticed.

“At the last meeting they asked three times where the sites actually run,” he said. “Not which software. Where. They looked through that window every time they asked.”

“We do not own the building.”

“I am not writing that we own a bank.”

“The servers belong to Ivo’s company.”

“Yes. Put that in as well. Independent hosting, physical systems here, application with us. It is a better answer than pretending location does not matter because we can draw the layers.”

He added one paragraph. It brought us a meeting.

The office also made disagreement less domestic. Sander could leave after an argument without having to pass through my kitchen. Bram could speak to me privately in the corridor. Niels could close the filing cabinet and go home while invoices remained unpaid inside it.

The first customer meeting showed what the doors changed.

At home, visitors had sat on my sofa with laundry visible through the bedroom door if anyone shifted far enough. In the bank, Bram met them at reception and led them through the secure entrance. Niels cleared the meeting table. Sander’s diagrams hung on a wall. Koen wore a shirt without a slogan because Bram had asked and complained until the visitors arrived.

The customer wanted reassurance that five owners without employees could support a national organization.

They asked about escalation, continuity, key-person risk and whether requests were recorded. Bram answered with examples. Koen showed the issue tracker. Niels explained the maintenance agreements. Sander described how Raster and the customer data could be rebuilt independently of the commercial modules we were replacing.

I began explaining why no single private component controlled the core, then noticed the customer’s director looking toward the server-room window.

“Our systems run here,” Bram said. “The hosting company is independent from us. They handle physical infrastructure and connectivity. We handle the application and its data. If either company stops, the other does not take the whole service with it.”

The customer signed a maintenance agreement large enough to cover the rent for a year.

That evening I returned to my living room. Pale squares marked where the monitors had stood. The table held two chairs and a lamp.

Renske arrived with takeaway food and placed the containers between the marks.

“Do you miss them?” she asked.

“They will be at the office tomorrow.”

“I know.”

The refrigerator started in the kitchen.

“Yes,” I said.

She pushed one of the containers toward me. “Eat before it gets colder.”

* * *
# Midnight, 2000

*Hosting operations room, Enschede — Y2K changeover watch.*

At eleven fifty-eight, every clock in the room showed a different time.

The hosting company had synchronized its servers. Our workstations had been checked, corrected and checked again. The wall clock above the office door remained four minutes slow because nobody trusted it enough to repair it and everyone trusted it enough to use while making coffee.

Ivo had arranged three monitors in the operations room. One displayed alerts, one network traffic, and one a list of customer contacts with boxes to tick after verification. Paper copies lay beside them in case the database chose midnight as its final act.

We had spent months preparing for Y2K.

Dates had been stored with two-digit years because memory was once expensive and the twentieth century had seemed permanent. Systems might interpret 00 as 1900, sort records incorrectly, reject certificates or schedule work a hundred years early. Some risks were obvious. Others hid in devices whose manufacturers no longer existed.

Raster stored four-digit years. Customers imported older dates. Servers ran operating systems we did not control. Routers, billing software, certificates and backup schedules carried time in ways we had not needed to inspect before.

Hosting customers had sent contact details. People brought food, sleeping bags and champagne. Koen printed a checklist titled **KNOWN END OF WORLD CONDITIONS**. Niels printed a second checklist without jokes and placed it underneath.

Renske arrived at ten wearing clothes suitable for a party rather than a server room. She had spent the first part of the evening with friends and intended to leave after midnight for another gathering.

“You know the century does not change until next year,” Eva said when she arrived with Marit.

“I came for the computers, not the calendar argument,” Renske replied.

Eva had brought the calendar argument anyway.

At eleven, a customer in New Zealand reported no problem. At eleven thirty, someone in Australia reported that a batch job had produced invoices dated 1900, then discovered it was a test intended to verify their staff were watching. Ivo did not find this funny.

At midnight in Helsinki, one customer’s monitoring service sent a false certificate warning. Koen called them, learned they had restarted it with an old configuration and removed the event from the list.

As Dutch midnight approached, conversations shortened. People checked clocks they had spent weeks teaching not to surprise them.

Ivo counted down according to server time. The wall clock declined to participate.

At zero, the monitors continued.

Network traffic rose as people sent messages, refreshed pages and tested systems. Alerts appeared for scheduled checks. One backup wrote into a directory named `1000101` because its programmer had added 1900 to a two-digit year twice. The data remained intact. Koen renamed the directory and wrote the fault down.

Somebody opened the champagne. The cork struck the ceiling.

Renske kissed me before I chose whether to watch the monitoring screen or her. People hugged, shouted, checked phones and returned to terminals.

For the next hour we called customers.

The municipal site displayed the correct date. The broadcaster published its first 2000 story. The public terminals printed receipts. One old server believed Saturday was Monday but continued serving pages. A customer’s accounting export failed because of a field nobody had included in the test data. Bram helped them describe it without accusing the new century.

At half past one, the work slowed.

On television, presenters stood in city squares asking whether the danger had been exaggerated. One guest said the absence of catastrophe proved common sense had prevailed over panic. Koen threw a bread roll at the screen.

“It proves people spent three years fixing it,” he said.

Niels looked at the completed checklist. “It also proves customers can call us at midnight.”

“That is what maintenance is for,” Bram said.

“Some of them have maintenance.”

The distinction began an argument over unpaid invoices until Eva asked whether accounting disputes were traditional at the birth of a millennium.

Renske left shortly after two. I walked her through the empty bank corridors to the entrance.

“You look happy,” she said.

“We prepared and nothing happened.”

“You make that sound like a result.”

“It is.”

She kissed me again, then cycled toward the fireworks.

At four, people slept in chairs and beneath desks. Ivo and I walked past the racks checking lights that told us little we had not already seen on the monitors.

The twelve servers with the globe logo remained powered and nearly unused.

“Still paying?” I asked.

“For now.”

An alert sounded in the operations room. We went back to see which old machine had remembered a different century.

* * *
# The Saturday blast — 13 May 2000

*Former bank building, Enschede — communications after the fireworks disaster.*

The first explosion sounded like the university’s high-pressure laboratory had failed again.

It was Saturday afternoon. Koen, Niels and I were in the bank building with two people from the hosting company. A customer wanted a new section online by Monday.

The sound struck the windows. A second followed, lower and much larger. The fire door shifted in its frame.

Outside, people stood in the street facing north-east. Smoke rose above the roofs. A cyclist came past fast enough to wobble.

“City centre! Fireworks!” he shouted without stopping.

The news sites knew less than the street. Local calls failed. Mobile networks became unreliable. IRC remained.

```
[15:43] <Kain> everyone here?
[15:44] <Pvos> bank office. koen niels me
[15:46] <Marit> home. windows shook
[15:47] <Spook> reports say Roombeek
```

A private message appeared from someone I knew who lived near Roombeek.

```
[15:51] <JeroenT> alive
[15:52] <Pvos> where are you
[15:55] <JeroenT> friend's house near Deurningerstraat. police blocked road
[15:56] <Pvos> injured?
[15:58] <JeroenT> no. glass everywhere
```

He could still reach IRC through a surviving connection but could not reach his parents. He gave me their number.

His mother answered after several attempts. I told her he was alive, not injured and unable to leave by the road he knew. She asked to speak to him. I explained that I was typing to him from an office across the city.

“Tell him to come home,” she said.

“I will.”

Official radio advised nearby residents to close windows and doors. I passed that on. Other messages named streets, relatives and people nobody in our room knew. Rumours arrived faster than corrections.

Television began showing the district from above. Houses burned beyond anything the channel could make smaller.

Near midnight, Jeroen joined IRC from his parents’ house.

```
[23:47] <JeroenT> home
[23:48] <JeroenT> showered twice. still smell smoke
```

I told him his mother had asked me to tell him to come home.

```
[23:49] <JeroenT> she mentioned that
```

The channel continued with names I did not recognize.

* * *
# Who gets paid — autumn 2000

*Company office, Enschede — cash-allocation meeting during delayed customer payments.*

The bank balance was fourteen thousand, eight hundred and twelve guilders.

The company owed more than that before the end of the week.

Niels wrote the number at the top of the whiteboard and underlined it once. Beneath it he listed rent, hosting, tax, telephone, insurance and five amounts owed to the five owners for work already done.

The final column was not salary in the usual sense. We paid ourselves when cash allowed it. When it did not, the company recorded the amount as debt. On paper, everyone continued earning. In shops, the paper had no purchasing power.

“Two customers promised payment,” Bram said.

Niels pointed at a second list. “Veldhuis promised Friday. It is Tuesday. The municipality promised after internal approval, which has no date. The museum says it sent the money. The bank has not noticed.”

Koen studied the board. “Hosting late?”

“Ivo already gave us a month.”

“Rent?”

“No.”

“Tax?”

Niels looked at him.

“I am collecting bad options. Sometimes they travel in groups.”

“Do not put prison in the group.”

The office table had become an accounting surface. Monitors remained along one side, but invoices, statements and handwritten lists occupied the centre.

Bram’s mortgage left automatically. Sander’s transport company would stop arranging journeys if an invoice remained unpaid. Koen had already borrowed from family once and said he could do it again in a tone that meant he did not want to. Niels shared expenses with someone whose regular income had become part of our planning without her agreement. I paid rent and still had the architecture reserve.

Niels wrote it under **available if Pieter agrees**.

Twenty-six thousand remained. I had already used six thousand for hardware, travel and bills the company had not repaid.

“We need cash damage,” Niels said. “Not what we owe. What breaks this week?”

The conversation lasted two hours because every practical answer exposed something somebody preferred to keep private.

Bram said his payment could wait, then admitted the mortgage account would overdraw. Sander asked for less than the full amount, but the transport company wanted all of its invoice. Koen insisted his rent was flexible until Bram asked whether the landlord had said so. Niels proposed paying himself nothing. Koen asked whether that was a decision or a habit.

I offered to put ten thousand from the reserve into the company as a loan.

Koen leaned back. “Good. This week survives.”

Niels did not write yet. “How much remains outside?”

“Sixteen thousand.”

Bram rubbed one thumb along the edge of the table. “You have been clear about the reserve from the start. I want to say that before this becomes something else.”

“It is my money.”

“Yes. We know.”

“Then what is the question?”

He took longer than usual to answer. “I’m trying to decide whether I have one question or three. Why keep sixteen. What happens when that is gone. And whether we are all using the word *risk* for the same thing.”

“I want money that does not disappear whenever a customer pays late. If this fails, I want to be able to live.”

Koen nodded. “Yes. Obviously. I would keep it too.” He looked at the board. “I would also be annoyed at you for having it. Both seem available.”

Sander looked at the board. “If the company stops, you have sixteen thousand and a claim on the company for sixteen more.”

“If the company stops, the claim may be worthless.”

“You still have the first part.”

“Yes.”

Niels finally wrote the loan beneath the reserve. “Then we show both. No owner loan inside the operating balance. Otherwise we will begin pretending money exists because Pieter can choose to move it.”

“I am moving it.”

“Today.”

We agreed on payments. Hosting and rent first. Sander’s transport. Enough for Bram’s mortgage account. Koen’s rent after he stopped objecting. Niels received less than he had earned but more than zero. I received nothing and transferred ten thousand as a documented loan.

The next morning, Bram and I called overdue customers.

He began with Veldhuis.

“Yes, I understand your customer has not paid. I am not asking you to create money. I need a date five people can use.”

He listened, told a story about a supplier who had once promised him *soon* for three months, then waited while the person laughed despite not wanting to.

“No, not soon. Tuesday or Friday.”

After the call he wrote **FRIDAY — CALL THURSDAY** beside the invoice.

“They can pay half,” he said. “The whole amount was impossible, so they kept promising all of it.”

My calls were shorter.

The municipality explained its procedure. I explained that the procedure had exceeded its own duration. The employee repeated it more slowly. I asked which person could release the invoice. She said the system did not work through one person. We ended with more detail and no date.

Niels took the next call. He asked for the purchase-order number, listened, and said, “Read it again.” One digit had been entered incorrectly. The invoice moved that afternoon.

Koen found a technical contact at another customer who offered to walk a copy of our invoice to finance if we fixed a minor fault before lunch. Sander objected that the fault was covered by maintenance and should not need barter. Then he fixed it because the rent remained due.

By Friday, two partial payments arrived.

Sander received money first. He looked at the transfer confirmation and closed the browser.

“I dislike being the reason everyone knows what I need.”

Bram started to answer, stopped and said, “Yes.”

Koen made a joke when his rent was transferred, then went downstairs for coffee before Niels finished.

That evening Renske came to my apartment after a day in which one of her projects had lost funding and two people had argued about which promise no longer counted. She put her bag on the floor and said, “I have no useful opinion left.”

I told her about the board anyway.

Halfway through, she held up one hand. “Are you asking me what they meant?”

“I’m telling you what happened.”

“You keep looking as if there is a correct answer behind my face.”

“There might be.”

“There isn’t tonight.” She took off her shoes and sat with her feet beneath her. “They can be grateful, angry, frightened and unfair at the same time. So can you.”

“That does not help decide what to do.”

“You already decided what to do. You transferred the money.”

The company had enough cash for the week. On Monday, another invoice became late.

Niels erased the date beside it and wrote a new one underneath.

* * *
# The PDF — 2000

*Company office — emergency conversion of a university project catalogue into a website.*

The university’s list of active projects existed as a PDF because nobody could agree who owned the information required to make anything else.

Public relations commissioned the website. Research administration supplied part of the document. Faculties supplied other parts. Project leaders corrected their own entries when they noticed errors. Some projects appeared twice. Others were missing because the person responsible had changed jobs.

The PDF was seventy-three pages long. A courier brought the printed copy in a cardboard envelope although we already had the file. The first page had a coffee ring. Three corrections were written in the margin in different handwriting.

Each entry looked structured until the exceptions began: two departments, no end date, three contacts, a description continuing beneath a photograph on the next page. One project had a title in the place where every other entry put a faculty. Another had no title at all, unless the line above its photograph counted.

The university wanted the website in five days.

“They do not have a database?” Koen asked.

“The PDF is the database,” Bram said.

Koen lifted the paper copy. “This is dead wood with page numbers.”

“Of what?”

Nobody at the university had answered that question.

The fee was too low for the work as described and large enough to pay one urgent bill if we finished quickly. We accepted it.

Sander asked for the source. Public relations sent a word-processing document that differed from the PDF in twelve entries. Another office sent a spreadsheet containing only funded projects. A faculty secretary sent corrections by fax. The paper curled as it came out and slid behind Niels’s filing cabinet. We found the last page the following morning.

Niels placed the sources beside one another.

“Which one is true?”

“The published PDF,” Bram said.

“Except where somebody complains.”

“Then write down who complained.” Bram picked up the fax. “Otherwise tomorrow this becomes the truth because it arrived last.”

I extracted the text and wrote a parser around the recurring shapes. Titles appeared in one font, departments in small capitals, contacts after a repeated label. It found most entries. The remainder collected in a directory as fragments: captions mistaken for descriptions, contact names split across columns, one entire project absorbed into the footnote of the previous page.

Koen read the rejected fragments aloud while waiting for a deployment.

“‘Transregional framework for—’ no, it ends there. Very transparent.”

“The rest is beneath the photograph.”

“Of a windmill.”

“It is an energy project.”

“Then the windmill has supplied more context than the faculty.”

For three days, the office filled with biotechnology initiatives, cultural exchanges, water research, regional programmes and collaborations whose names contained more ambition than description. The laser printer warmed the room. Fax paper gathered on the floor. Bram called project offices and returned with corrections that contradicted the corrections already taped to the wall.

At the review meeting, five university employees recognized different errors. One project belonged to a faculty that had merged but still used its old name. Another had ended but retained funding. A third existed administratively and had not begun.

The public-relations manager asked who would maintain the site.

Everyone looked at someone else.

“The editor can have separate users,” I said. “Who should they be?”

Public relations offered to coordinate. Research administration objected. Faculties controlled their own information. A faculty representative said project leaders should update entries directly. Someone else said they could not be trusted to use common categories.

On launch day, one final request arrived. Projects should be grouped by faculty, except interdisciplinary projects, which should appear under every participating faculty without being counted more than once.

The PDF had solved this by placing each project where somebody thought it belonged.

I added relationships between projects and faculties and asked for a primary faculty for display. Research administration said choosing one had political meaning. Public relations said the same project could not appear three times. A project leader said the collaboration existed because no faculty was primary.

We created an interdisciplinary section and copied selected projects into faculty overview pages without changing the totals.

At the launch, the projector made every heading blue. A dean praised the university for making its research transparent. Behind him, two administrators disagreed quietly about a project assigned to the wrong programme. Bram folded the printed programme into quarters and pushed it beneath a wobbling table leg.

The invoice was paid within ten days.

We did not receive another university project.

* * *
# Quiet machines — 2000

*Hosting facility, Enschede — review of announced demand against actual server use.*

The bubble first appeared to me as a room full of fans.

Ivo opened the secure door and let me carry one end of a server toward an empty rack. The machine belonged to a new customer whose press release described a European platform for distributed commerce. It weighed twelve kilograms and contained nothing that explained the sentence.

“Third one this week,” Ivo said.

“For them?”

“For companies with maps in their logos.”

The hosting business had grown. New racks filled rooms that had once been storage. Customers asked for redundant power, multiple upstream providers and service guarantees written by lawyers. Some needed all of it. Others needed to tell investors they had it.

One customer used two old machines continuously. Traffic rose every morning, fell at night and remained modest but persistent. Their bills were paid. Their administrator called before changes and apologized after mistakes.

Another installed twenty servers, announced a launch and produced almost no visible traffic. Their invoices arrived late because the next funding round had not closed. They ordered another rack before paying for the first.

A third sold services mainly to other Internet companies. Those companies used its contracts to support their own growth plans, which justified more investment and more infrastructure. Money moved through the circle while users remained expected later.

I asked Ivo for traffic graphs.

“No.”

“I do not need customer names.”

“You already know some.”

“Aggregated traffic.”

“No.”

“Why?”

“Because they pay us to run machines, not to provide you with a theory.”

We were eating chips in the loading area. Ivo did not sound offended. He sounded as though I had asked for a key.

“I can see which racks are quiet.”

“You can see boxes. Some are pre-launch. Some process data locally. Some are backups. Some encrypt traffic. A machine can matter without filling a graph.”

“I know.”

“No. You know now. Before I said it, you had a pattern you liked.”

One of his partners offered me a chip.

I continued watching the things ordinary work made visible. Deliveries arrived. Racks filled. Upstream links expanded. Customer invoices became lunch topics only when non-payment affected the host. I did not receive names or private figures.

The public story said Internet use was growing rapidly.

That was true. Real people used email, search, forums, news, banking, games and services that had not existed five years earlier. Our customers wanted websites because people visited them. The market’s fiction had attached itself to something real.

The mismatch was in the expected scale and timing. Companies bought capacity for users they did not yet have because investors valued future growth more than present revenue. Network providers used those orders as proof of demand. Startups used their infrastructure commitments as proof they were ready for the users promised in their forecasts. Each purchase made the next purchase easier to justify.

At dinner, I explained this to Renske for too long.

We were in her apartment. She had cooked. I had arrived with notes and placed them beside the plates without noticing that I had turned dinner into a meeting.

“There is a loop,” I said. “Not everywhere. Some companies have real demand. But some of the growth is companies buying from one another because the purchases justify the valuations that fund the purchases.”

She ate while I drew arrows between hosting, bandwidth, equipment and investment.

“What happens when one stops?”

“The next company cannot show the expected growth. Funding slows. It stops buying. The demand behind another forecast disappears.”

“When?”

“I do not know.”

“Which company starts it?”

“I do not know.”

“How much of the market is the loop?”

“I do not know.”

She pushed the notes away from her plate. “You have discovered that some companies spend money they have not earned.”

“It is more structured than that.”

“I believe you. What are you going to do?”

I had opened a brokerage account several weeks earlier.

Shares were simple enough. Buying one meant owning a small part of a company. Selling shares I did not own would require borrowing them, selling them and buying them back later. If the price rose instead of fell, the loss had no fixed ceiling.

The bank also sold warrants. A put warrant was a security issued by the bank whose value followed another share, index or basket. It did not require me to borrow the underlying shares. I paid a fixed amount for the warrant. If the basket fell far enough below a specified level before the expiry date, the warrant could rise sharply. If the basket stayed high, fell too late or merely moved less than expected, the warrant could expire worthless.

The limited loss attracted me. I could be wrong and lose only what I put in, not more than I owned. The leverage attracted me too. A relatively small reserve could produce a much larger return if the fall was large enough.

The limitation was also the trap. I did not only have to be right about direction. I had to be right before the warrant expired. Every month that passed reduced the remaining time in which the fall could happen. The bank set the spread between buying and selling prices and might offer poor prices when markets moved quickly. If the issuing bank failed, the claim depended on the failure. A correct theory could still become a total loss.

Renske had stopped eating.

“You opened the account already?”

“Yes.”

“Why did you not tell me?”

“I have not bought anything.”

“That is not what I asked.”

“I was trying to understand it first.”

“We have spent three months talking about taking a holiday, perhaps finding a larger place, whether your company can keep paying you. Was the account part of any of those conversations?”

“No.”

“How much are you thinking of risking?”

“I have not decided.”

“That means you have decided it is possible.”

“The reserve is mine.”

“I know whose name is on it.” She stood and carried her plate to the kitchen. “You always say that as if ownership answers every question.”

“It answers whether I need permission.”

“I did not ask for permission over your money.” She turned at the counter. “I am asking whether you intend to build a life with me while making the large decisions somewhere else.”

The sentence was not precise. Neither of us made it more precise.

I said the maximum loss would be bounded. She asked what would change if the entire reserve vanished. I said I would still work, still have the company loans and still pay my share of anything we agreed to. She asked why I called the reserve protection if losing it changed nothing.

The food went cold.

“I need to go home,” I said eventually.

“You are home every time you are working. That is part of the problem.”

I left without my notes. She brought them to the office two days later because she needed her table back.

I told the other owners what I was considering.

The conversation did not divide itself cleanly. Koen called it gambling, then wanted to know the product code. Niels asked for the maximum loss, expiry, issuer and whether I had accounted for the spread. Sander argued that seeing unused capacity did not mean the market had failed to price it. Bram asked whether I had considered how it would feel when a customer cancelled work and the position rose.

I said the failures would happen whether I bought the warrant or not.

“That is not the whole question,” Bram said, then abandoned the sentence when a customer called.

Ivo refused to discuss it.

“I have not given you customer data,” he said. “Do not tell anybody I did.”

“You did not.”

“Good. Then we do not need the conversation in which you persuade me.”

Machines continued arriving. Some stayed quiet. Announcements grew larger. Payments grew later. The market fell, recovered and rose again.

I began to believe I was early.

* * *
# The first position — November 2000

*Pieter’s living room and bank telephone service — purchase of a limited downside warrant.*

I placed the order by telephone because the bank’s website did not support the warrant.

The employee asked for the product code. I read it from the prospectus. The warrant followed a basket of European telecommunications and network-equipment shares. It would expire in the autumn of 2002. The strike price sat below the basket’s current level.

If the basket remained above that level, the warrant would end with no value. If it fell below it, the bank would owe value according to the distance, adjusted by the warrant ratio and whatever time remained. Before expiry, the market price also depended on volatility and the bank’s willingness to quote a price.

The employee asked how many.

I looked at the amount I had written.

Eighteen thousand guilders would buy the position I had calculated. It was more than half the reserve and less than the company had owed its owners during the worst month. The comparison had no financial relevance and complete emotional relevance.

I ordered fewer.

The total became fifteen thousand, four hundred and sixty guilders including costs.

The employee read the risk statement. I could lose the entire investment. Warrants moved quickly. Liquidity was not guaranteed. The issuer normally provided prices but did not promise that I could sell whenever I wanted.

“I understand,” I said.

I understood each sentence and had never lived inside their consequences.

He placed the order.

For several minutes, nothing changed. Then the position appeared in my account as a line of numbers. Its value was immediately lower than what I had paid because the bank sold at one price and bought back at another.

I had lost hundreds of guilders without the market moving.

Koen watched over my shoulder.

“That is efficient.”

“I can still sell.”

“For less.”

“Yes.”

“So the first service provided by finance is regret.”

That evening I told Renske the amount.

She was at my apartment, standing beside the table we had once been able to see only after the company moved out.

“You bought it today?”

“Yes.”

“I thought we were still discussing whether you would.”

“I was discussing it.”

“With yourself.”

“I told you what I was considering.”

“You told me the mechanism. You did not tell me you were going to risk fifteen thousand guilders this morning.”

“I did not know the final amount until I called.”

“You chose it while someone waited on the telephone.”

“Yes.”

She sat down and pressed both hands against her eyes.

I began explaining why the loss was limited. She lowered her hands.

“Please stop explaining the maximum. I know what all of it means.”

“What do you want me to say?”

“I do not know yet. I expected to be part of the part before the decision.”

“It is not joint money.”

“I know.” Her voice became quieter, not calmer. “That is why I cannot tell you not to do it. It is also why you can keep making decisions that change what we can plan and then say nothing changed because the account is yours.”

“The holiday did not depend on the reserve.”

“The holiday is not the argument.”

“Then say the argument.”

“I have been trying.”

She left before midnight. She did not take the book she had brought.

For the first week, the basket rose.

A telecommunications company announced a merger. An equipment supplier exceeded expectations. Analysts said network demand would continue because Internet traffic doubled repeatedly and mobile data had barely begun. Each statement contained enough truth to weaken my position.

The warrant lost a quarter of its value.

I checked once a day, then several times. This produced more information and no additional control. A favourable move could reverse during lunch. A press release from a company I had never heard of could change the value of the basket before I understood why.

Niels asked whether the position had rules.

“What do you mean?”

“At what loss do you sell. At what gain. What fact proves the idea wrong. You have rules for customer deployments.”

“I am working them out.”

“You placed the order.”

“The timing mattered.”

“It usually does after an order.”

I wrote rules.

If the position fell below half its original value, I would review the thesis rather than sell automatically. If actual network use rose fast enough to justify the infrastructure orders, the thesis was wrong. If companies continued ordering capacity while delaying existing invoices, it remained. If the warrant doubled, I would sell enough to recover the original stake.

The rules looked objective until a price moved and required me to decide which fact it represented.

In January, the basket fell sharply. The warrant rose above its purchase price.

I sold nothing.

Then the basket recovered and the warrant fell again.

Renske asked what it was worth while we waited for a train. We had seen each other less since the argument and had agreed not to let every meeting become about the position. This lasted until the train was delayed.

“About twelve thousand,” I said.

“How much did you put in?”

“Fifteen.”

“So three is gone.”

“On paper.”

She looked at the ticket in her hand. “Paper bought these.”

I began explaining intrinsic value, time value and the fact that the position could recover. She looked down the platform until I stopped.

“What is losing it doing to you?” she asked.

“Every new fact feels personal.”

The train arrived before she answered.

In February, the company needed money again. A customer delayed a major project. Two smaller clients disappeared after their investors withdrew. Niels presented the figures without mentioning the warrant.

I could have sold it for eleven thousand and loaned the money to the company. The position might later become worthless. The company’s need was immediate.

I did not sell.

I deferred my own payment, called customers and helped Bram win a small maintenance contract. The company survived the month.

Nobody accused me during the meeting. Three days later Sander came in late, put his wet coat over a chair and asked what the warrant was worth.

“Eleven or twelve.”

He stared at the screen behind me. “We are losing clients. You have a thing that becomes more valuable if more of them fail. I know you did not cause that. I still have to sit in the same room with it.”

“I bought it because I thought the failures were coming.”

“I know why you bought it.”

He opened his own computer and did not continue.

By spring, the basket fell again. The warrant doubled.

According to my rule, I should have sold enough to recover the stake. I waited three days because the decline looked faster than before. On the fourth, the bank widened the spread. The value shown on the screen was no longer the amount I could receive.

The basket recovered part of the fall.

I sold enough to recover twelve thousand, not fifteen.

The remaining position had cost me less in net cash. I began calling that safer, although I still checked it every day.

In the office, the same decline arrived as cancelled work, reduced hosting and customers asking us to cut everything except the confidence in their announcements.

One of them asked Bram to postpone our invoice until after a funding round scheduled for a date they would not name.

He put the request beside my account statement and went to make coffee.

* * *
# The last position — 2001

*Company office and hosting facility — closure of the market position during the dot-com collapse.*

The first envelope came back from an office park outside Amsterdam with **ADDRESSEE UNKNOWN** stamped across the window.

We had sent the invoice twice and called until the number was disconnected. The customer’s website still ran on one of Ivo’s servers. Its home page announced a partnership, expansion into Germany and employment opportunities.

Nobody answered email.

Ivo powered down the server after the hosting bill reached three months.

For several hours the address returned an error. Then the domain showed an advertisement from the registrar.

This happened again with variations.

One client reduced a complete site to a single page saying its launch had been postponed. Another offered shares instead of payment. A third stopped paying while issuing press releases. A useful service lost funding because its investor had lost money somewhere else. Two companies merged and kept the worse website because that contract was harder to end.

The Web continued. Email, search, forums and small business sites did not disappear with valuations. Traffic in the bank building rose while racks emptied. The hosting company removed machines that had once appeared to prove limitless demand. Empty units reappeared between customers whose services people used.

Our company survived by becoming less impressive in proposals and more useful in practice. We maintained old sites, repaired other suppliers’ work and accepted jobs too small for agencies that still had receptionists. Bram stopped saying *strategic platform*. Sander built what customers would pay for and kept the rest in notes. Koen did more support because broken things produced invoices more reliably than visions. Niels learned which customers would pay late before their project managers admitted it.

The warrant rose.

In March, the remaining position was worth sixty-eight thousand guilders.

I sold another part and moved the proceeds to savings. Then I loaned the company twenty thousand.

The loan allowed us to pay old balances and begin a project before its first instalment arrived. It also made the amount the company owed me larger.

Koen signed the agreement and said, “Congratulations. You are now our bank.”

Niels checked the interest clause. “A bank would charge more.”

“That is why he is a bad bank.”

Bram did not laugh. He came to my desk later, began one sentence twice and abandoned both versions.

“What?” I asked.

“Look, I tried this in the car and it sounded better.” He sat on the edge of the other desk. “Nobody is saying you should have emptied the account into the company. At least, I am not. And I do not think anyone thinks the money belongs to us.”

“I know.”

“Yes, but every time somebody says this is uncomfortable, you answer one of those accusations. Then we have to say we did not make it, and you win a conversation nobody was having.”

“What conversation are we having?”

“I do not know yet.” He stood again. “I think that is why it keeps coming back.”

By summer, daily movements in the position exceeded our monthly office costs. A bad day for telecommunications could add more than five people earned through work. A recovery could remove it before lunch.

I began selling in portions.

I sold too early after one fall and too late after another. Once, the bank stopped quoting a price for forty minutes during a sharp move. Recorded music played while the number on the screen changed by more than the price of a car. When someone answered, the market had partly reversed. The delay happened to help me. It did not make the instrument safer.

Every sale reduced the remaining exposure and made the cash harder to imagine as temporary. I moved it into several accounts because the deposit-guarantee limit had become another number I had learned to fear.

Renske and I had postponed a holiday twice. We had also looked at one larger apartment and disagreed about whether looking meant anything. After the first large sale, I told her we could go whenever her work allowed.

“What about the company?” she asked.

“They can manage for two weeks.”

“You never said that before.”

“It was not true before.”

“And now it is true because you have money?”

“Because we have improved support and I am not the only person who understands the core.”

“That sounds like the answer you prepared after hearing my question.”

“It is still true.”

She folded the travel brochure. “Do you remember buying the warrants without me?”

“Yes.”

“I am trying to work out whether this is the same decision continuing to happen.”

“It gives us more choices.”

“It gives you more choices. Some of them include me.”

“That is not fair.”

“No.” She pushed the brochure toward me. “Neither was finding out afterward.”

We did take the holiday later that summer. I brought no computer and called the office every day. On the fourth day, Renske took the telephone from me while Bram was speaking and told him to call back only if the building was on fire.

Bram said something I could not hear.

She laughed, returned the telephone and went swimming without waiting for me.

The company’s changed exposure became explicit during a proposal for a national cultural organization.

The project was large enough to stabilize us for most of a year. It required months of work before the first substantial payment. The customer said procurement rules prevented a larger advance. Bram believed they intended to pay. Niels said intention had no date. Sander wanted the work because it would support parts of the architecture we had postponed. Koen asked whether the procurement rules prevented them from paying existing suppliers on time.

I said we could take the risk.

Niels looked at the forecast. “The company cannot finance three months.”

“I can increase the loan.”

“That changes your answer. It does not change this column.”

“We would have a contract.”

“We had contracts with companies whose post came back.”

“This one is publicly funded.”

“So was Netvorm.”

The argument became untidy. Sander wanted the project and resented the condition that made it possible. Bram wanted a break and kept talking through it. Koen suggested accepting only if the customer paid enough in advance to prove its procurement rules could bend; Niels said proof was not a cash-flow category.

I repeated that I could cover the gap.

Sander closed his notebook. “That is the problem with every number now. You can put money beside it until it stops frightening you. The rest of us still have to decide whether the company could survive the same choice without you.”

“I am part of the company.”

“Yes. You are also the emergency exit.”

Koen stood by the window. “Back then you had more to lose. Fine. But if it all went wrong, you could still run out like the rest of us.” He scratched at an old sticker on the glass. “Now you can lose a lot and not be in the same place afterward. I do not know what to call that.”

“That is not my fault.”

“I did not say it was.” He looked back at the table. “I said it is in the room.”

We rejected the proposed payment schedule. Bram negotiated a smaller first phase with a real advance. The customer spent two weeks saying this was impossible and then accepted.

Afterward, Niels added a column to the forecasts showing company exposure without owner loans.

“What is that?” I asked.

“What the company can do before you decide to rescue it.”

“I am not outside the company.”

“No. That is why the old sheet remains too.”

I helped him check the formulas.

In August, after another fall, I sold the last warrants.

The position had not reached the highest value it would ever show in retrospect. Parts of the basket might continue falling. Expiry was still more than a year away. The same leverage that had multiplied the gain still exposed it to recoveries, time and the bank’s price.

I closed it because the original claim had become true enough. The infrastructure market was breaking. Customers were gone. Racks were empty. Remaining in the position no longer tested the pattern; it tested how long I could resist wanting the maximum.

After costs, losses and the money already recovered, the total was a little over three hundred thousand guilders.

Not enough to remove every limit. Enough to live for years without salary. Enough that a late invoice no longer reached my rent.

I told the company after the ordinary accounts meeting.

Niels finished customer receipts, debts, owner balances and loans before closing the folder.

“How much?” he asked.

I gave them the figure.

Koen whistled, then looked embarrassed by the sound. Sander asked when I had sold the last part. Bram asked what I intended to do with the money. I said I would keep most of it safe, leave the loans in place and continue working.

“For now?” Koen asked.

“Yes.”

Bram opened a bottle of wine left by a customer. We drank from office mugs because the glasses had disappeared during the move.

Koen raised his mug. “To the first bastard who became rich by predicting that our customers would stop paying.”

Niels said, “Not rich.”

“Thank you, Niels.”

“Financially independent within reasonable assumptions.”

“That is much better.”

The laughter arrived unevenly. Sander joined late. Bram did not finish his wine.

A client called about a broken form. Koen answered and spent ten minutes discovering that the user had entered a date in the wrong field. When he hung up, the office returned to the accounts still open on the table.

* * *
# Turn on the television — 11 September 2001

The telephone rings a little before three.

I am working at the desk in the living room. The company has an office, but I have brought the accounts home because the figures are easier to distrust when nobody is waiting for the answer.

“Turn on the television,” a friend says.

“What channel?”

“Any channel. Now.”

The picture takes several seconds to appear.

A tower stands against a blue sky with smoke pouring from a black opening near the top. The camera is too far away to show scale. The smoke makes the building look damaged rather than inhabited.

“What happened?”

“A plane. They think.”

I change channel.

The same tower from another angle.

**LIVE — NEW YORK**

A presenter says *small aircraft*. Another says *passenger plane*. A witness has heard an explosion. Someone in a studio is explaining the difficulties of flying near Manhattan.

I change channel again.

The first channel is now showing the impact recorded from a street. The aircraft is visible for less than a second before the picture shakes and people begin running.

On the computer, IRC has already made several events from it.

```text
<strobe> accident?
<Kain> that is not a small plane
<packetwitch> cnn says navigation failure
<strobe> cnn does not know
<ivo> transatlantic routes normal
<Spook> why would the routes not be normal
```

The telephone remains against my ear.

“Are you still there?” I ask.

“Yes.”

The television returns to the long shot. Both towers fit inside the frame. Smoke moves east. The presenter is speaking to a man who claims to understand aviation security.

Something enters from the right.

For a moment it belongs to the picture without belonging to the story. It is too low, too fast, already committed to the line it is taking.

The second aircraft disappears into the other tower.

Fire comes out through the far side.

Nobody on the television speaks.

My friend says, “Fuck.”

The presenter begins again, but his voice no longer fits the words prepared for an accident.

IRC updates faster than I can read it.

```text
<packetwitch> second plane
<Kain> that was live
<strobe> attack
<Spook> america is going to hit someone
<Kain> who
```

“They will strike back,” I say.

“At who?”

“I don’t know.”

The question reaches the room before any answer does.

I change channel. The second aircraft enters the frame again.

On another channel it enters from farther away. On a third, the picture stops before impact and begins again. Presenters repeat what is known, then repeat what was known two minutes earlier because that version has words around it.

The company channel fills with customers asking whether websites should go black, whether the Internet will fail, whether American traffic should be blocked, whether we know anything not shown on television.

We do not.

Ivo posts that the routes are working.

Someone asks who did it.

The question is copied into three channels.

The telephone is still against my ear. Neither of us is speaking.

On television, the aircraft enters the frame again.
