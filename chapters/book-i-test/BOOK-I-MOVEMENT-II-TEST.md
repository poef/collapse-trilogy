# Book I — Movement II test draft

**Diagnostic artifact. Provisional prose. Biographical firewall intentionally suspended for this pass.**

# Back at the architect’s desk — August 1997

The image disappeared when the editor changed the title because the title was also the filename.

Nobody had intended this. The first customer had wanted readable addresses, the second had wanted titles to update automatically, and somebody had connected the two requests by using the title to name the stored image. By the time I returned from HIP, three layers of the platform depended on the mistake.

The bug report lay on my keyboard beneath a note in thick blue marker.

**WELCOME BACK, HACKER.**

Bram had added a drawing of a bucket.

I took off my coat, hung it over the chair and started tracing the image through the system. The office occupied two rooms above a shop. The front room contained sales, administration and a table intended for meetings. The back room contained development, two desks, three computers and a cupboard that no longer closed because it held manuals for software we had stopped using.

The field at HIP had taken three days to build and one morning to remove. Here the system remained exactly where I had left it, including the part that was wrong.

That was comforting.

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

I repaired the image bug before going home.

The title changed. The image remained.

* * *

# The public terminal — 1998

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

That restraint felt different from 1993.

The old contest had asked whether we could enter, remain and avoid damaging the machine. Here we had permission to find the edge and an obligation to stop when the people responsible understood it. The stopping point was explicit. That made the work smaller and, unexpectedly, easier to enjoy.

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

I paid for lunch. The predecessor company later used the terminal review in demonstrations as evidence that our system had been tested by hackers.

The story became cleaner each time it was told. In the final version, we had attacked the terminal, discovered a serious flaw and responsibly saved the project. The nested customer page, the coffee, the workshop manager’s caution and the supplier engineer’s useful objections disappeared.

Koen kept the train receipt for six months and forgot to give it to anyone.

* * *

# Company by invoice — 1998

I created my first company because a form had been missing for four months.

The predecessor had agreed to pay me a staged architecture fee for designing and building the open core. The money came from a government programme intended to produce reusable software and employment. The total was ninety-six thousand guilders, paid over two and a half years if the project continued to meet its milestones.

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

The predecessor received my first invoice with visible relief. Accounts payable could process a supplier. The director signed it. The grant administrator attached it to a milestone report. A week later, money arrived.

For an hour I was richer than I had ever been.

Then I moved most of it into separate accounts for tax, future months and costs associated with the project. The numbers remained large but stopped feeling spendable. They were allocated before I touched them.

Renske came to my room that evening. I showed her the balances on the screen.

“Is that all yours?” she asked.

“Legally, for the moment.”

“That is an alarming answer.”

I explained the tax reserve, the months of unpaid work, the staged schedule and the amount the project would need if the predecessor delayed again. She sat on the edge of the bed while I divided the total into categories.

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

The predecessor company did not announce its death.

It stopped completing sentences.

A payment expected on Friday would arrive after the weekend. A customer contract was nearly signed. The grant administrator needed one clarification. Salaries were delayed because a bank transfer had been entered incorrectly. The director was in a meeting with people who could solve the immediate problem.

Each explanation described a future in which the company still existed.

The first customer called me at home on a Tuesday evening.

Their website had stopped updating. The proprietary editorial layer still accepted changes, but the publishing process failed before reaching the open core. They had called the office and heard only the answering machine.

“I no longer work evenings for them,” I said.

The technical contact waited. “Can you make the site publish?”

I knew where the failure would be.

“That part of the system belongs to them.”

“We paid them for a working site.”

“I know.”

“Who do we call?”

I gave him the director’s mobile number. He had already tried it.

I went to the office the next morning. Bram was there, sitting at the meeting table with three unopened envelopes. The back room computers were off.

“Where is everyone?” I asked.

“Two people went home. One is talking to the accountant. The director is at the bank.”

“Customer publishing is down.”

“Yes. So is email for half the office.”

I turned on my machine.

Bram watched me. “Before you begin, we need to know who you’re doing this for.”

“The customer.”

“They do not have a contract with you.”

“They have a broken site.”

“I understand the technical condition. I mean who carries the obligation after you repair it.”

I did not answer because the machine had begun checking its disk.

The open core still ran on the customer’s server. The proprietary publisher depended on a licence service hosted by the predecessor. That server was reachable but no longer updating its state. I could restore the service without copying code or taking ownership of the publisher. I could not promise it would remain available if the company’s systems were shut down.

I repaired the licence process and called the customer. Then I wrote down exactly what I had changed.

By afternoon, two more customers had called.

The director returned from the bank without money. He closed the door to the front room, which did not prevent us hearing his side of several telephone calls. The accountant arrived. A lawyer followed. People began using the word *bankruptcy* as a possible outcome rather than a description.

I asked whether the next architecture payment would be made.

The director looked at me as though I had asked about the weather during a fire.

“I don’t know.”

The last two payments never arrived.

For the next week, the company existed in overlapping legal states. Customers still had contracts. Staff still had keys. Servers still answered. The grant programme still expected reports. The bank controlled some payments. The director could authorize actions but not create money. Nobody could tell me whether keeping a service running preserved value or interfered with assets that would belong to a receiver.

The open core simplified one part of the problem. Its licence did not change when the company failed. Customers could continue using it. I could continue maintaining it. The source repository existed outside the office systems because I had insisted on public access.

The proprietary editorial layer was different. We could keep it alive temporarily where customers already possessed a licensed copy, but we could not simply take it. Over the following months we would replace it, customer by customer, with a new editor built around the open core.

At first there was no *we*.

There was Pieter Vos Software, an invoice account, a room, one computer and several customers asking whether somebody could keep their sites alive.

Koen said yes before I finished explaining.

We were sitting in Marit’s room at the old Thursday table. The new residence network had made the terminals unnecessary, but one remained beneath a pile of papers. Koen had a system-administration job and no savings worth naming. He also had no mortgage, children or patience for the idea that employment was safer merely because someone else signed the salary transfer.

“So we take the customers who want to come,” he said. “We replace the closed part. We keep the core. What is the difficulty?”

“Money.”

“That has been a difficulty before.”

“Ownership.”

“Yours?”

“Ours, if you join.”

He stopped smiling.

“I thought you were asking me to work with you.”

“I am.”

“As an employee.”

“No.”

“Why not?”

“Because I cannot guarantee a salary. And because the company will depend on the people doing the work. They should own it.”

Koen leaned back and looked at Marit, who had been pretending to read while listening to every word.

“Is this one of his good ideas?” he asked.

“It is at least a real offer,” she said. “You should still ask what happens if the customers leave.”

“They leave,” I said.

“And the debts?”

“We would share them.”

Koen considered this for perhaps ten seconds.

“All right.”

“You should think longer.”

“I have thought about working with you for years. The company part is paperwork.”

I recognized the sentence.

Sander took six days.

He had worked on parts of the predecessor system and understood it better than anyone except me. He could hold several architectural possibilities in his head and return to an edge case months after everyone else had forgotten it. Travel required planning and some buildings treated his body as an exception the architect had not considered. The predecessor had once received assistance to make his work possible; none of that explained why I wanted him in the new company.

I visited him at home because asking him to travel to a company that did not yet possess a room seemed absurd.

“I want you to join as an owner,” I said.

He looked at the papers I had brought. “How much work?”

“As much as we can find.”

“No. How many hours?”

“I don’t know.”

“And pay?”

“I cannot promise regular pay yet.”

“Then what exactly are you offering?”

“A share of the company. Equal voice over the business. Work on the replacement editor and the core.”

He read the first page again.

“Is this because you cannot afford to employ me?”

“Yes, partly.”

The answer hurt him. I saw it and continued because the rest mattered.

“It is also because I do not want to employ you. I want you to be one of the people the company belongs to.”

“That sounds generous.”

“It isn’t meant to be.”

“What is it meant to be?”

“Accurate.”

He put the papers on the table. His room contained a workstation, speakers, shelves of science fiction and a model aircraft suspended from the ceiling. I had known him for years and had never asked who built the aircraft.

“I need to think,” he said.

“Of course.”

“You are not going to explain why I should say yes?”

“No. You know the risks better than I do.”

Six days later he called and asked whether ownership included the right to disagree with the architecture.

“Yes.”

“And if you still decide?”

“Then we have found the difficult part.”

He joined.

Bram took longer because his risk was not abstract. He had a partner, regular expenses and a habit of paying bills before reminders arrived. The predecessor owed him salary. Joining us meant accepting that the unpaid amount might never become cash and that the new company could fail before its first year ended.

He met me in a café and made me describe every customer separately. Which ones had called. Which ones had paid the predecessor. Which ones needed the proprietary editor replaced. Which contacts trusted us and which trusted only the old contract. He asked what Koen would do, what Sander could do, and who would speak to customers when I answered the words instead of the fear.

“You,” I said.

“That is not a business plan.”

“It is part of one.”

“What part do you do?”

“The system.”

“And the company?”

I began listing invoices, maintenance, support and replacement work. Bram let me continue until the list became long enough to expose the missing category.

“Who makes sure the people remain able to work together?” he asked.

“We already know each other.”

“Yes. That is why this might survive. It is not why it will survive automatically.”

He joined anyway.

Niels came through Koen several weeks later. He did not care about websites and said so during the first evening. He cared about the fact that three invoices had different payment terms, two customers had misunderstood whether maintenance included new features, and nobody could tell him the company’s actual bank balance without opening four envelopes.

“You need somebody to stop treating numbers as opinions,” he said.

“Do you want a job?” I asked.

“No. I want a share if I’m going to discover how bad this is.”

All five of us became owners through agreements too provisional for the lives they now contained.

Pieter Vos Software remained the legal vehicle because changing it immediately would have cost time and money. The name on invoices was mine. The company behind it no longer was.

Customers followed unevenly. Some stayed with the bankrupt estate until a receiver released them. Some hired us for maintenance. Some left for larger suppliers. A few technical contacts called me directly because I had trained them and they knew which parts of the system would survive.

The first new invoice went out under my name and belonged to all of us.

The first payment arrived on a Thursday.

Koen brought beer. Bram brought food. Sander brought a list of everything the replacement editor should eventually do. Niels brought the bank statement and explained that the payment was already partly owed to tax, hosting and three people who had advanced expenses.

We celebrated the remainder.

The company had failed. The core had survived.

Something else had begun inside the legal shell I had created to solve a missing form.


* * *

# The first replacement — 1999

The first customer to leave the bankrupt company did not think of itself as leaving.

Its technical manager called and asked when we would restore the old editor permanently. I explained that we could keep their existing installation running for a while, but we could not promise the licence service or proprietary code would remain available after the bankruptcy process ended.

“So you are taking over support,” he said.

“We can support the open core.”

“And the editor?”

“We need to replace it.”

“With what?”

“Another editor.”

There was a pause long enough for him to ask somebody else in the room whether he had understood me correctly.

“You are proposing to rebuild the product we already bought.”

“Only the part we cannot legally maintain.”

“Will it look the same?”

“No.”

“Will it do the same things?”

“Eventually, enough of them.”

He asked for a meeting.

We arrived with four people because we did not yet know how to appear as a company. Bram wore a jacket. Koen did not. Sander brought a stack of diagrams. I brought the source code and assumed this was sufficient evidence that continuity existed.

The customer’s meeting room contained the head of communications, the technical manager and a purchasing officer whose first question concerned the status of their original contract.

Bram answered. The bankrupt company still existed as a legal process. We were a separate company owned by people who had built and supported much of the system. The open core could continue under its licence. The proprietary editor could not simply become ours. We proposed a replacement under a new agreement.

The purchasing officer asked whether this meant paying twice.

“In part,” Bram said. “You paid for a system from a company that can no longer maintain it. We cannot repair the bankruptcy. We can preserve the part that remains available and replace the part that does not.”

I would have said yes. Bram’s answer contained the same fact and allowed the meeting to continue.

We demonstrated the replacement editor on a machine borrowed from Koen’s employer. It could change text, add images and publish through the open core. It could not yet reproduce several workflow features the customer used every week.

The communications manager noticed immediately.

“We need scheduled publication,” she said. “The weekly bulletin is prepared on Thursday and goes live Monday morning.”

“We can add that,” Sander said.

“And the approval step?”

“We can add roles.”

“Can you add them before next month?”

Sander began describing the underlying model. The customer listened for perhaps thirty seconds before looking at Bram.

Bram said, “We can give you scheduled publication first. Approval will follow after we have mapped who actually approves what. At the moment the old system says one person does, but you have already described three exceptions.”

The communications manager smiled. “There are more.”

The meeting became a description of work rather than software. Who prepared the bulletin when someone was ill. Who changed emergency notices. Which department could publish directly and which needed approval. What happened when the person with final authority was on holiday.

I took notes and began seeing structures. Sander asked about states and transitions. Koen asked what happened when the editor failed on Sunday. Bram asked who would be blamed if the Monday bulletin did not appear.

The answer to that question produced more useful information than the workflow diagram.

The customer agreed to a three-month replacement project and monthly maintenance. The amount was not enough to pay all of us regularly. It was enough to make the company more than an emergency.

We worked in my living room.

The first weeks were not a founding story. They were migration. We copied content, mapped old identifiers, repaired broken images and reproduced customer habits we had previously regarded as defects in the proprietary layer. Every piece of continuity contained someone’s dependence.

Sander built the scheduling system and made it general enough for future customers. Koen wrote import scripts and then spent two nights handling exceptions the scripts had exposed. Bram sat with the communications staff and discovered that “approval” meant different things depending on whether the text came from a director, a department or a crisis team. Niels had not joined yet, so invoices lived in a folder beneath my monitor and became urgent only when somebody opened it.

Renske saw less of me.

She was working for a media and community organization whose own deadlines did not move when our customer called. We met late, often in my room after everyone else had gone. The room smelled of warm monitors and food. She would move printouts from the bed, ask whether I had eaten, and tell me about people whose names I repeatedly forgot because I encountered them only through her stories.

One evening she arrived while Sander and I were still arguing about scheduled states. She waited twenty minutes, then put on her coat again.

“I thought we were going out,” I said.

“We were.”

“We’re nearly finished.”

Sander looked at the screen. “We are not.”

Renske laughed despite herself.

“I’ll see you tomorrow,” she said.

“I can stop.”

“You can. You have not.”

She left.

The next day I went to her work at lunchtime. I had never visited before. Her office contained posters, newsletters, two telephones and people asking one another questions while walking between rooms. She was in a meeting. I waited near reception and watched her life continue without me.

When she came out, she was surprised rather than pleased at first.

“I’m sorry,” I said.

“For working?”

“For assuming your evening could remain pending until mine became available.”

She considered this. “That is closer.”

We ate sandwiches on a bench outside. She told me about the project she had been trying to describe for weeks. I listened long enough to discover that the problem was not the software they used, although software appeared in every complaint.

The customer’s new editor went live on a Sunday night.

At six Monday morning, the scheduled bulletin published automatically. At nine, the technical manager called to say nobody had noticed the replacement.

He meant it as praise.

The open core had survived because its licence allowed it to cross the boundary. The human work of crossing took four owners, three months and a customer willing to pay for the same continuity twice.

That invoice became the first one large enough to make the company feel possible.

* * *

# Four computers in the living room — 1999

The company began work each day when the second person arrived.

The first person was always me because the office was my living room.

I woke beside the room in which we worked, carried yesterday’s mugs to the kitchen and moved whichever papers had reached the sofa overnight. Four desktop computers and four CRT monitors occupied the large table. They did not fit. Two monitors faced the wall at angles that forced their users to sit sideways. The fourth computer stood beneath the table and collected dust, crumbs and the occasional kicked cable.

There was one telephone line for calls and another for the modem. When both were in use, nobody could reach us and nobody inside could reach the Internet without asking who considered their connection more important.

Koen usually arrived first. He entered without knocking after the first month because knocking caused me to leave the keyboard and because the door was rarely locked while I was awake.

On the morning the branch argument began, he brought a paper bag containing six cheese rolls and one apple.

“Breakfast,” he said.

“For five people?”

“The apple is divisible.”

Niels arrived behind him carrying the post. He had collected it from the box downstairs because three envelopes were visibly from customers and he no longer trusted me to distinguish an invoice from advertising before opening it.

“Veldhuis paid,” he said.

Koen raised both hands.

“Half,” Niels added.

Koen lowered them.

“They deducted the disputed maintenance hours.”

“They agreed to those hours,” I said.

“They agreed someone had worked them. Their finance department has not agreed they should pay for them.”

“That is the same thing.”

Niels put the envelope on my keyboard. “It becomes the same thing after the money arrives.”

Sander came at ten. He had arranged transport with a friend because the buses between his neighbourhood and my building required a transfer at a stop with no shelter and a kerb too high to use reliably. He arrived irritated with the journey and carrying a folder thick enough to change the day before he opened it.

Bram came last, after visiting a customer who believed its website had become slower. It had not. Their office connection had become slower, but they wanted us to attend a meeting because they had already complained about the website in front of their manager.

By eleven, the room contained five owners, four computers, seven open customer problems and no place to put the coffee pot.

We worked.

That part was easier than explaining the company to anyone outside it. Koen fixed deployment scripts and answered support calls in a tone that made customers believe the machine had misbehaved personally. Sander built the new editorial interface, replacing the proprietary layer one customer at a time. Bram travelled, demonstrated, translated and returned with requirements that were often stories about people rather than software. Niels sent invoices, reconstructed promises and gradually learned enough of the code to repair simple faults when everyone else was busy.

I changed the core.

At one, Bram began cooking onions because the cheese rolls were gone and nobody had planned lunch. The kitchen door remained open. He shouted questions about a customer’s publication process while stirring the pan.

“They have six editors and one person who approves everything,” he said. “Except the person who approves everything is away two days a week, and on those days the communications manager wants somebody else to publish without becoming the approver forever.”

“Roles,” I said.

“They have roles. They also have holidays.”

“Temporary delegation.”

“Good. How much?”

“I need to design it.”

“They need a number this afternoon.”

“Then the number is wrong.”

“All numbers before the work are wrong. Some are still useful.”

Niels looked up from the invoices. “This philosophy explains our accounts.”

Renske arrived while Bram was dividing pasta among six plates. She had expected to spend the afternoon with me. I had remembered the plan but had not understood that it required the company to leave.

She stood inside the door holding a book and surveyed the room.

“Am I early?”

“No,” I said.

Koen checked the clock. “For which thing?”

I moved a stack of printouts from the sofa. “We can go later.”

Renske put her book down. “You said you needed to finish one customer problem.”

“I did.”

“How many are left?”

“Different ones.”

Bram handed her a plate before the conversation became a verdict. She sat on the sofa beside three boxes of backup tapes and ate with us.

Nobody treated her as a visitor. This was partly hospitality and partly because the living room had lost the ability to distinguish company from private life. People used my kitchen, answered my telephone and knew which floorboard woke me when someone crossed the room after midnight. Renske could not visit me without entering the company, because the company occupied the space in which I existed.

After lunch, Sander opened his folder.

The first page contained a diagram of the editorial system. The current version treated each document as one thing with one current state. Editors could change it, preview it and publish it. The new customer’s delegation problem could be added as another role.

Sander’s proposal changed the premise.

Every editor would work in a separate workspace. Changes would remain isolated until they were merged into the published version. A team could prepare a campaign without exposing unfinished pages. Two people could alter different parts of the same site. Approval became the act of merging one workspace into another. Previous states remained available. Conflicts could be shown rather than silently overwritten.

He had built enough of it to demonstrate.

On the screen, he created two workspaces from the same site. In one, he changed the home-page title. In the other, he replaced an image and moved a paragraph. He merged the first workspace into the main site, then the second. The system detected that the changes did not conflict and combined them. When he altered the title differently in both workspaces, it stopped and asked which version should survive.

Koen leaned over his shoulder.

“That solves the campaign problem.”

“It solves much more than that,” Sander said. “We stop pretending there is only one present. People work in possible versions, then decide which one becomes the site.”

Renske had opened her book but was listening.

Niels asked how much storage it required.

“More, but not absurdly more. Most items share history.”

Bram asked how he would explain it to a customer who currently confused preview with publication.

“You explain that they work in a private version until they are ready.”

“And when two people change the same paragraph?”

“They resolve the conflict.”

“Who is they?”

“The people whose work conflicts.”

Bram laughed once. “You have met organizations.”

Sander did not smile. “The conflict already exists. The current system hides it by letting the last save win.”

He was right.

I asked about identity. If a document existed in three workspaces, was it one document with three states or three related documents? What did a link point to before merge? Could one workspace branch from another? Did permissions belong to the item, the workspace or both? What happened when a template changed beneath an old branch? How long did history remain? Could customers export one workspace without the rest?

Sander answered each question. He had thought beyond the demonstration. The proposal was not a feature attached to the system. It was a different system waiting inside it.

That was why I could not accept it.

“We should not build this into the core,” I said.

The room changed before anyone spoke.

Sander turned from the screen. “You have not found a reason it cannot work.”

“It can work.”

“Then what are we discussing?”

“Whether everything else should become a special case of versioned workspaces.”

“It would simplify everything else.”

“It would redefine everything else.”

“That is what architecture does.”

He began again, more slowly, as though I had missed the scale rather than rejected it. Current-state publishing was already a degenerate branch. Preview was a private branch with one user. Approval was a merge. Staging and production were branches. Rollback was selecting an earlier state. The concept could unify mechanisms we currently implemented separately.

The longer he spoke, the more persuasive it became.

I could imagine the system after the change. It would be powerful. It would also require every future feature to answer questions about branch identity, conflict and merge. A simple page editor would inherit the conceptual weight of a source-control system whether its users needed it or not.

“We need temporary delegation,” I said. “We do not need multiple realities.”

“That is a slogan, not an argument.”

“The argument is that the cost enters every part of the architecture.”

“So does the current assumption that there is one canonical state. You only do not see its cost because you chose it first.”

Nobody moved.

Koen had stopped eating. Niels looked down at the bank statement as though numbers might provide a neutral subject. Renske watched Sander rather than me.

I said, “The core remains based on one current state. We can build campaign workspaces outside it if a customer pays for them.”

“You have already decided.”

“Yes.”

“Before I showed you?”

“No.”

“How would I know the difference?”

I had no answer that would prove the sequence inside my head.

Sander closed the demonstration. He did not slam anything. That made the movement worse.

“I’ll implement delegation,” he said.

“You do not have to abandon the prototype.”

“I’m not asking permission to keep my own code.”

He gathered the diagrams. One sheet slipped to the floor. Renske picked it up and handed it to him. He thanked her without looking at me.

Bram asked Sander to help him estimate a different customer job. The request sounded artificial because it was. Sander said he would do it tomorrow and left early.

The room remained quieter after the door closed.

Koen eventually said, “I would use branches.”

“I know.”

“I also understand why you don’t want them everywhere.”

“That is not helpful.”

“It was not intended to be helpful. It was intended to prevent you rewriting the room into everyone agreeing with you.”

Niels took the empty plates to the kitchen.

Renske picked up her book. “Are we still going out?”

I looked at the unfinished code, the customer folder and the chair Sander had left at an angle.

“Yes.”

We walked for nearly an hour before she mentioned the argument.

“You were right about the architecture,” she said.

“I know.”

“That wasn’t praise.”

I waited.

“You told him the system would not contain his idea. What he heard was that the company would not contain his future.”

“He owns the company.”

“He owns a share. You own the architecture.”

“I designed it.”

“Yes. That is why your decision matters more.”

She stopped beside a canal and leaned against the railing. The water reflected windows from the houses opposite, each one broken by the movement of the surface.

“What should I have done?” I asked.

“I don’t know. Maybe the same thing, but not as though the useful part of the conversation ended when you decided.”

The next morning I went to Sander’s house.

He did not invite me in immediately. We stood in the hallway while I tried to explain what I had rejected and what I had not.

“I should have told you that I want you shaping the system even when the answer to this proposal is no,” I said. “I treated the architecture as the whole conversation because it was the part I could decide.”

Sander looked tired.

“Do you want me to say that is enough?”

“No.”

“Good, because it isn’t.”

He let me in.

We spent the morning separating useful pieces from the foundational proposal. Version history could exist without branches. Campaign workspaces could be an optional layer for customers who needed them. Conflict detection might later be useful in collaborative editing. None of this repaired the fact that I retained final authority, but it made the technical disagreement real again instead of only personal.

Years later we built most of the branch system for a customer who insisted they needed it. It worked. It was complex. Almost nobody used it.

That did not make Sander foolish in 1999. It meant the future he could see was real and still not the one we needed to inhabit.

By the time I returned home, three people were working in my living room. Koen had opened the window because of the heat. Niels had spread invoices across the table. Bram was on the telephone telling a customer that “urgent” needed a date attached to it.

Renske’s book lay beneath a stack of manuals where she had forgotten it.

I put it in the bedroom so the company would not absorb that too.

* * *

# Inside the bank — 1999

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

The hosting company belonged to Ivo and three others. They had come from the same broad hacker culture but built a different institution from ours. Physical access mattered to them. Power paths mattered. Cooling, fire doors, keys, tapes, upstream connections and which customer was allowed into which room mattered. Their systems had weight and temperature.

We hosted our customer sites with them before moving in. Afterward, the machines stopped being distant services and became boxes we passed on the way to lunch.

The move gave the company official hours without anyone declaring them. People arrived in the morning because the office was no longer where I slept. They left more often in the evening because going home now required a decision. We still worked late, but the work had a door that could be locked behind us.

Renske helped carry boxes and appeared relieved when my living room re-emerged beneath the equipment.

“I had forgotten the table was made of wood,” she said.

“It remains a table.”

“It has been a network topology for a year.”

The first week in the bank, everybody chose a desk and then ignored the choice. Koen worked wherever a machine was free. Bram needed the telephone and sat near the door because clients arriving lost could find him first. Niels placed invoices in a filing cabinet and labelled the drawers. Sander arranged his desk so he could reach every cable without asking someone to move a chair.

Ivo invited us to lunch downstairs with the hosting company.

Lunch became the place where the two businesses overlapped without merging. They discussed failed disks, difficult customers, unusual traffic and the cost of connectivity. We discussed editors, content, browsers and customers who wanted their organizational chart reproduced as navigation. Sometimes the same client existed in both stories and sounded like two different companies.

One afternoon, a delivery arrived containing twelve rack servers for a hosting customer none of us had heard of. The boxes filled the loading area. The customer’s logo showed a globe surrounded by arrows.

“What do they do?” I asked.

“Internet infrastructure,” Ivo said.

“That is not an activity.”

“It is what they put on the order.”

“Do they have users?”

“They have twelve servers.”

He would not tell me more. Customer privacy was not suspended because we ate soup together.

The machines were installed over two days. Their fans joined the larger sound behind the secure doors. For several weeks, almost no traffic crossed their ports.

When I asked Ivo about it, he said new services sometimes took time to launch.

“They are paying,” he added. “That is currently their most important protocol.”

The old bank building changed our status in ways the room itself did not justify. Customers heard *secure hosting in the former central-bank building* and imagined infrastructure larger than five owners in an awkward room. A prospective client visited, became lost twice, then visibly relaxed when they saw the access control and server rooms.

Bram noticed.

“We should put the building in the proposal,” he said.

“We do not own the building.”

“We rent here.”

“The servers belong to Ivo’s company.”

“We host with them.”

“That is accurate but sounds like we own more than we do.”

“It sounds like we know where our systems physically exist.”

He added one paragraph. It brought us a meeting.

The office also made disagreement less domestic. Sander could leave after an argument without walking through my kitchen. Bram could speak to me privately in the corridor. Niels could close the filing cabinet and go home while invoices remained unpaid inside it.

We had wanted separation.

The first customer meeting in the new office showed what the doors changed.

At home, customers had sat on my sofa with a monitor humming beside them and a pile of laundry visible through the bedroom door if anyone shifted far enough. The informality sometimes helped. It also made every disagreement feel like a visit that had gone wrong.

In the bank building, Bram met the customer at reception and led them through the secure entrance. Niels had cleared the meeting table. Sander’s diagrams were pinned to a wall instead of spread between plates. Koen wore a shirt without a slogan because Bram had asked and complained about it until the visitors arrived.

The customer wanted reassurance that five owners without employees could support a national organization.

They did not ask this directly. They asked about escalation procedures, continuity, key-person risk and whether support requests were recorded. Each question described a fear that the company might vanish if I became ill or bored.

Bram answered with examples. Koen showed the issue tracker. Niels explained maintenance contracts. Sander described how the system could be rebuilt from the public source and customer data. I began explaining why no single binary or licence server controlled the core, then noticed the customer’s director looking toward the server-room window rather than at me.

“Our systems run here,” Bram said. “The hosting company is independent from us. They handle the physical infrastructure and connectivity. We handle the application and its data. If either company stops, the other does not take the whole service with it.”

That was the answer.

The customer signed a maintenance agreement large enough to cover the office rent for a year. They later told Bram that the separation of responsibilities had made us seem mature.

We had not designed it to seem mature. We had rented the only room we could afford near servers operated by friends. The appearance was not false. It was a useful interpretation of circumstances.

That evening, after everyone left, I returned to my living room. The table held only two chairs, a lamp and the marks left by monitor stands. The room looked larger and less inhabited.

Renske came over with food. We ate at the table without moving anything first.

“Do you miss them?” she asked.

“They will be at the office tomorrow.”

“The office will still be there tomorrow. I meant whether you miss having them here.”

I listened to the room. The refrigerator started in the kitchen. A bicycle passed outside. No fan, keyboard or modem filled the silence.

“Yes,” I said.

She reached across the table and took my hand.

We had wanted separation.

We acquired it one door at a time.

* * *

# Midnight, 2000

At eleven fifty-eight, every clock in the room showed a different time.

The hosting company had synchronized its servers. Our workstations had been checked, corrected and checked again. The wall clock above the office door remained four minutes slow because nobody trusted it enough to repair it and everyone trusted it enough to use while making coffee.

Ivo had arranged three monitors in the hosting operations room. One displayed system alerts, one network traffic, and one a list of customer contacts with boxes to tick after verification. Paper copies lay beside them in case the database chose midnight as its final act.

We had spent months preparing for Y2K.

Dates had been stored with two-digit years because memory was once expensive and the twentieth century had seemed permanent. Systems might interpret 00 as 1900, sort records incorrectly, reject certificates, calculate negative ages or schedule work a hundred years early. Some risks were obvious. Others hid in devices whose manufacturers no longer existed.

Our own platform stored four-digit years. That did not end our responsibility. Customers imported old dates. Servers ran operating systems we did not control. Routers, power systems, billing software and backup schedules carried time in ways we had never needed to inspect before.

The preparations had turned the building into a temporary community again.

Hosting customers had sent contact details. People brought food, sleeping bags and champagne. Koen had printed a checklist titled **KNOWN END OF WORLD CONDITIONS**. Niels had printed a second checklist without jokes and placed it underneath.

Renske arrived at ten wearing clothes suitable for a party rather than a server room. She had spent the first part of the evening with friends and intended to leave after midnight for another gathering.

“You know the century does not change until next year,” Eva said when she arrived with Marit.

“I came for the computers, not the calendar argument,” Renske replied.

Eva had brought the calendar argument anyway.

Marit was no longer part of our daily company life, but she knew enough people in both businesses that nobody asked why she was there. She placed bags of food on the table and began moving cups away from electrical equipment.

At eleven, a customer in New Zealand reported no problem. At eleven thirty, someone in Australia reported that a batch job had produced invoices dated 1900, then discovered it was a test intended to verify their staff were watching. Ivo did not find this funny.

At midnight in Moscow, nothing happened that affected us.

At midnight in Helsinki, one customer’s monitoring service sent a false certificate warning. Koen called them, learned they had restarted it with an old configuration and removed the event from the Y2K list.

The room became quieter as Dutch midnight approached.

This was the kind of crisis I could understand. The possible failures had names. Each system had an owner. Preparation had produced checklists, fallback procedures and telephone numbers. Uncertainty remained, but it had been divided into tasks.

At eleven fifty-nine, everyone stopped pretending not to watch the clocks.

Ivo counted from ten according to the synchronized server time. The wall clock refused to participate.

At zero, the monitors continued.

Network traffic rose as people sent messages, refreshed pages and tested systems. Alerts appeared for machines whose scheduled checks ran at midnight. Most were expected. One backup began writing into a directory named `1000101` because its programmer had added 1900 to a two-digit year twice. The data remained intact. Koen renamed the directory and wrote the fault down.

Somebody opened the champagne.

The cork struck the ceiling. Renske kissed me before I had decided whether to watch the monitoring screen or her. People hugged, shouted, checked phones and returned to terminals.

For the next hour we called customers.

The municipal site displayed the correct date. The broadcaster published its first 2000 story. The public terminals printed receipts. One old server believed Saturday was Monday but continued serving pages. A customer’s accounting export failed because of a field nobody had included in the test data. Bram helped them describe it without accusing the new century.

At half past one, the work slowed.

Nothing spectacular had happened.

On television, presenters stood in city squares asking whether the danger had been exaggerated. One guest said the absence of catastrophe proved common sense had prevailed over panic. Koen threw a bread roll at the screen.

“It proves people spent three years fixing it,” he said.

Niels looked at the completed checklist. “It also proves our customers can call us at midnight and expect an answer.”

“That is what they pay maintenance for,” Bram said.

“Some of them.”

The distinction began an argument over unpaid invoices that lasted until Eva asked whether accounting disputes were traditional at the birth of a millennium.

Renske left shortly after two. I walked her through the empty bank corridors to the entrance.

“You look happy,” she said.

“We prepared for a problem and the preparation worked.”

“Nothing happened.”

“Yes.”

She smiled. “You’ve learned to value that sentence.”

Outside, fireworks continued over the city. I watched her cycle away before returning through the locked doors.

At four, people slept in chairs and beneath desks. The server rooms continued their even mechanical sound. Ivo and I walked past the racks checking indicator lights that told us almost nothing we had not already seen on the monitors.

The twelve quiet servers with the globe logo remained powered and nearly unused.

“Still paying?” I asked.

“For now.”

We went back to the operations room.

The expected catastrophe had arrived as work, then mostly failed to become disaster.

For one night, everyone’s preparation had the same purpose.

* * *

# The Saturday blast — 13 May 2000

The first explosion sounded like the university’s high-pressure laboratory had failed again.

It was Saturday afternoon. We were in the office because a customer wanted a new section online by Monday and because days of the week had become suggestions rather than boundaries. Bram was at home. Sander was working from his own machine. Koen, Niels and I were in the bank building with two people from the hosting company.

The sound arrived as a flat blow against the windows.

Koen looked up from his screen. “Sonic boom?”

“They are not allowed over the city,” Niels said.

“They are not allowed to break laboratories either.”

A second sound followed, lower and much larger. The building moved.

Not visibly. A pressure passed through the room, touched the windows and continued. Something fell in the corridor. The fire door shifted in its frame.

Everyone stood.

Outside, people had emerged from buildings along the street. They faced north-east. A column of smoke rose above the roofs, dark at the base and widening as it climbed.

“The university,” Koen said.

The smoke was in the wrong direction, but cities seen from the ground did not arrange themselves according to maps.

A cyclist came toward us fast enough to wobble. He shouted before reaching the corner.

“City centre! Fireworks!”

We asked where. He did not stop.

Sirens began from several directions. More people gathered in the street. Someone had a portable radio and turned it up. The presenter knew there had been an explosion but not where. Another person said a petrol station had gone up. Somebody else said a military aircraft had crashed.

We went back inside because the office contained computers.

The news sites did not yet know. Local telephone calls failed or rang without connection. Mobile networks became unreliable within minutes. IRC remained.

The ordinary channels filled with questions.

```
[15:43] <Kain> everyone here?
[15:44] <Pvos> bank office. koen niels me. smoke north-east
[15:46] <Marit> I am home. windows shook
[15:47] <Spook> reports say Roombeek
[15:49] <Bram> calling from outside city. phones bad
```

A handle I knew appeared in a private message. He lived near Roombeek.

```
[15:51] <JeroenT> alive
```

I wrote back too quickly and had to correct the sentence.

```
[15:52] <Pvos> where are you
[15:55] <JeroenT> friend's house near Deurningerstraat. police won't let us leave this way
[15:56] <Pvos> injured?
[15:58] <JeroenT> no. glass everywhere. whole sky black
```

The room became a communications point because it happened to remain connected. Nobody appointed us. People joined from student rooms, offices and providers elsewhere. They reported which streets were closed, who had reached family and which rumours had no source.

We made a list on the whiteboard.

Alive. Unknown. Outside city. Near blast. Family informed.

Niels called numbers repeatedly while I stayed on IRC. Koen searched local systems for official information and refused to treat every new message as fact. The hosting company kept the network running and stopped one customer from using the sudden traffic spike as a promotional opportunity.

At four, television showed the first aerial images.

A residential district burned. Roofs were gone. Fires moved between houses. The scale made our earlier guesses feel obscene.

We stopped saying *the explosion* because there had been several.

JeroenT remained inside a restricted area. He could reach IRC through a surviving connection but not his parents by telephone. He gave me their number and asked me to tell them he was alive.

His mother answered after nine attempts.

I said my name and heard her prepare not to understand why a stranger was calling.

“Jeroen is alive,” I said. “He is near Deurningerstraat with friends. He is not injured. The police have blocked the roads.”

She made a sound and then asked me to repeat every part.

I did.

“Can I speak to him?”

“Not by telephone. I am typing to him.”

“Tell him to come home.”

“He says the police will not let them leave in that direction.”

“Then another direction.”

“I’ll tell him.”

I did not explain that directions around a disaster were no longer ordinary choices.

Rumours of chemicals began in the channel. The fireworks storage was inside an industrial site, someone said. Another person claimed there were gas cylinders. Nobody knew whether smoke posed a danger beyond the fire itself. Jeroen’s parents lived downwind from the black column.

Koen said, “We should not tell people to evacuate based on IRC.”

“They can see the smoke.”

“That does not tell us which way it moves at ground level.”

Niels had found a local radio report advising residents nearby to close windows and doors. That was official enough to pass on. Jeroen then wrote that police near him were telling people to move away from the area.

I called his parents again.

I told them what the radio had said, what Jeroen had heard, and that I did not know more. His father said they would leave for relatives outside the city.

I felt responsible for the decision without having made it.

By evening, the whiteboard contained more confirmed names than unknown ones. The unknowns remained visually larger because every empty line drew attention. People arrived at the office looking for information. Bram came in from outside the city. Marit brought food nobody ate. Renske called from another town where she had spent the day with friends. She knew people in Enschede too, but none near the blast. She began making her own calls rather than staying on the line to worry about me.

The disaster did not become our story. It surrounded us and used some of our channels.

We kept IRC open.

At midnight, Jeroen reached his parents. The police had moved him through a different route. He joined the channel from their house and typed that he had showered twice and still smelled smoke.

Only then did I notice my hands were shaking.

Renske arrived after one. She had taken the last train she could and walked from the station because taxis were occupied. The office was full of people speaking quietly. Television repeated the same images.

She sat beside me and placed her hand over mine on the table.

“You can stop typing for a minute,” she said.

“There are still two people not confirmed.”

“Koen is watching.”

I looked at him. He nodded.

We went into the corridor. I had spent the day answering specific questions: where, who, alive, injured, reachable. Without them, the event had no edge.

“I thought it was the laboratory,” I said.

“So did other people.”

“We joked.”

“You did not know.”

“That does not alter the joke.”

“No. It alters what it meant when you made it.”

She stayed until morning.

Months earlier we had prepared for midnight and celebrated when nothing happened. On an ordinary Saturday, catastrophe arrived without a checklist and made our preparation irrelevant except for the parts built for something else.

The IRC channel had been designed for conversation.

For one day, it became a roll call.

* * *

# Who gets paid — autumn 2000

The bank balance was fourteen thousand, eight hundred and twelve guilders.

The company owed more than that before the end of the week.

Niels wrote the number at the top of the whiteboard and underlined it once. Beneath it he listed rent, hosting, tax, telephone, insurance and five amounts owed to the five owners for work already done.

The final column was not salary in the usual sense. We paid ourselves when cash allowed it. When it did not, the company recorded the amount as debt. On paper, everyone continued earning. In shops, the paper had no purchasing power.

“Two customers have promised payment,” Bram said.

Niels pointed at a second list. “Veldhuis promised Friday. It is now Tuesday. The municipality promised after their internal approval, which has no date. The museum says they sent it, but the bank has not developed a spiritual relationship with their transfer.”

Koen looked at the total. “What if we pay hosting late?”

“Ivo already gave us an extra month.”

“Rent?”

“The building owner did not.”

“Tax?”

Niels stared at him.

“I’m collecting options.”

“You can collect prison as an option if you want. I am not putting it in the plan.”

The office table had become an accounting surface. The monitors remained along one side, but invoices, bank statements and handwritten lists occupied the centre. The same group that once decided who needed the working terminal now decided who needed money.

Equal ownership did not produce equal lives.

Bram’s mortgage payment left automatically. Sander had transport and equipment costs that could not be deferred without reducing his ability to work. Koen could survive on little and had already borrowed from family once. Niels shared expenses with someone who had a regular income but did not consider that an unlimited company credit line. I paid rent and had the architecture reserve.

Niels included it on the whiteboard under **available if Pieter agrees**.

Twenty-six thousand remained. I had used six thousand over the previous year for company costs that had not returned, including hardware, travel and two months of urgent bills. The amount was known to everyone. That did not make it shared.

“We need to decide what has to be cash,” Niels said. “Not what we owe. We owe everything. Which payments become damage if they do not happen this week?”

The conversation took two hours because nobody wanted to describe personal need as a claim against the others.

Bram said he could wait, then admitted the mortgage account would become overdrawn. Sander said he needed less than the full amount, but the transport company required payment before continuing his arrangement. Koen said he could manage and later revealed that managing meant delaying his rent. Niels proposed paying himself nothing until Bram asked whether that was arithmetic or embarrassment.

I offered to put ten thousand from the reserve into the company as a loan.

The room went quiet in a way numbers had not caused.

“That solves this week,” Koen said.

“It gives us time to collect the invoices.”

“And after?”

“After depends on the invoices.”

Bram leaned back. “How much are you keeping?”

“Sixteen thousand.”

“For what?”

“I don’t know yet.”

Niels uncapped the marker and recapped it without writing. “The company owes you six thousand already. If you add ten, it owes sixteen. We can record that.”

“I know.”

“Bram asked why you are keeping it.”

“I heard the question.”

“Then answer it in whatever form you have.”

I looked at the reserve on the board. The number had begun as part of a payment for architecture, then become distance from administrative failure. The company was now the failure it could protect me from.

“I want some money that does not disappear whenever a customer pays late,” I said. “I want to know I can survive if this stops.”

Nobody objected to the desire.

That made the distance between us worse.

Koen had joined without a reserve. Sander had joined by accepting that ownership might pay less than employment. Bram had brought obligations into a company that could not meet them reliably. Niels had joined because our numbers needed categories and was now watching one owner preserve an exit category for himself.

“You told us about it from the beginning,” Bram said. “So this isn’t an accusation that you hid money. But we should not pretend the same risk means the same thing to all of us.”

“I’m not pretending.”

“You do when you say *we might fail*. You can fail and still have sixteen thousand guilders.”

“After the loan.”

“Yes. After saving us.” He rubbed his face. “That is why this is difficult. You are helping, and the help proves you can leave.”

The sentence stayed in the room.

We decided on payments procedurally. Hosting and rent first. Sander’s transport. Enough for Bram’s mortgage account. Enough for Koen’s rent after he stopped saying it could wait. Niels received less than he had earned but more than zero. I received nothing and transferred ten thousand from the reserve as a documented loan.

The whiteboard balanced.

Nobody felt equal.

The next morning, Bram and I called every overdue customer.

He made the first calls because he could ask for money without sounding as though payment were a technical state the customer had failed to enter. He began with the work, referred to the invoice, and gave the person a way to explain the delay without pretending it had not happened.

I listened to him speak to Veldhuis.

“Yes, I understand your own customer has not paid. We are not asking you to create money. We are asking which date we can rely on, because five people here are making decisions from the answer.”

He paused.

“No, I don’t need *as soon as possible*. I need the Tuesday version or the Friday version.”

After the call he wrote **FRIDAY — CALL THURSDAY** beside the invoice.

“What did they say?” I asked.

“That their finance person is waiting for a director who is waiting for a customer. Also, they can pay half on Friday if we stop allowing the whole problem to remain one number.”

“Why didn’t they say that before?”

“Because nobody asked them a question they could answer without admitting the whole amount was impossible.”

My calls were shorter and less successful.

The municipality explained its payment procedure. I explained that the procedure had already exceeded its own stated duration. The employee repeated the procedure with more detail. I asked which person could release the invoice. She said the system did not work through one person. We ended with more understanding and no date.

Niels took over the next call and asked for the purchase-order number. It had been entered incorrectly. The invoice moved that afternoon.

The group’s competence did not arrange itself according to titles. Bram could make a debtor preserve dignity while promising cash. Niels could hear when a story concealed a wrong number. Koen knew which technical contact might walk an invoice to finance if a failing service made delay inconvenient. Sander remembered the exact customer request to which the disputed work belonged.

I had thought collecting payment meant proving that the debt existed.

By Friday, two partial payments arrived. We paid the amounts agreed on the whiteboard.

Sander received money first because his transport could not wait. He looked at the transfer confirmation and said, “I dislike being the reason everyone knows what I need.”

“You are not the reason,” Bram said. “The balance is.”

“That distinction helps you more than me.”

Koen’s rent was paid next. He made a joke about becoming a professional and then left the room while Niels processed the transfer.

The procedure kept everyone housed. It also required us to expose parts of our lives that employment normally allowed people to keep private.

Nobody felt equal.

That evening Renske found me at home copying the figures into my own records.

She listened while I explained the meeting, the reserve and the loan.

“What do you think they wanted?” she asked.

“The money.”

“Only the money?”

“No.”

I tried to describe the other part. They wanted the sacrifice to mean we inhabited the same future. They wanted my retained option not to stand outside the company like a private door. They also wanted me to keep it because using everything would be reckless and because nobody wanted responsibility for taking it from me.

“They want it to be yours without making them feel foolish for not having one,” Renske said.

“That is impossible.”

“Yes.”

She did not resolve it.

For the first time since the company began, an argument remained after the practical problem had been solved.

* * *

# The PDF — 2000

The university’s list of active projects existed as a PDF because nobody could agree who owned the information required to make anything else.

Public relations commissioned the website. Research administration supplied part of the document. Faculties supplied other parts. Individual project leaders corrected their own entries when they noticed errors. Some projects appeared twice under different names. Others were missing because the person responsible had changed jobs.

The PDF was seventy-three pages long.

Each entry looked structured until the exceptions began. Project title. Department. Contact. Funding source. Start and end date. Short description. Except when a project had two departments, no end date, three contacts, or a description that continued onto the next page beneath a photograph.

The university wanted the website in five days.

“They do not have a database?” Koen asked.

“The PDF is the database,” Bram said.

“No. It is a printout.”

“Of what?”

Bram had asked that question during the meeting. Nobody knew.

The fee was too low for the work as described and large enough to pay one urgent bill if we finished quickly. We accepted it.

I began by searching the PDF for repeated visual patterns. Titles used one font. Departments appeared in small capitals. Contact details often followed a line beginning with *Contact*, except where the word occurred in the description. Page breaks split entries unpredictably. Several characters had been converted incorrectly when the original document was made.

Sander said we should ask for the source file.

We did. Public relations sent a word-processing document that differed from the PDF in twelve entries and would not open without replacing fonts. A second office sent a spreadsheet containing only funded projects. A faculty secretary sent corrections by fax.

Niels laid the sources on the table.

“Which one do they consider true?”

“The published PDF,” Bram said.

“Except where it is wrong.”

“Then the person complaining is true.”

I wrote a parser for the PDF’s extracted text.

It found titles by typography converted into position, then looked for department names and contact markers within a plausible distance. It worked for perhaps eighty percent of the entries. I fixed the rest by hand and added exceptions until the program resembled a record of the document’s mistakes.

For three days, the office filled with university projects.

Biotechnology initiatives, cultural exchanges, water research, educational pilots, regional-development programmes and collaborations whose names contained more ambition than description. We knew their dates and contact people without understanding what most of them did.

The website was ready on the fourth day.

At the review meeting, five university employees attended. Each recognized different errors. One project belonged to a faculty that had recently merged but continued using the old name. Another had ended but retained funding. A third existed administratively but had not begun. The public-relations manager asked who would maintain the data after launch.

Everyone looked at someone else.

“The website can provide an editor,” I said.

“To whom?”

“That is what I’m asking.”

“Public relations can coordinate.”

The research administrator disagreed. Faculties controlled their own information. A faculty representative said project leaders should update entries directly. Someone else said they could not be trusted to follow a common format. The discussion expanded until the original PDF seemed stable by comparison.

I had extracted the visible structure in less than a week. The institution producing it remained unavailable to the same method.

We delivered the site with a simple editor and an import process nobody used again.

On launch day, public relations asked for one final change. Projects needed to be grouped by faculty, except interdisciplinary projects, which should appear under every participating faculty without being counted more than once in the total. The PDF had solved this by placing them where somebody thought they belonged.

The website required a rule.

I added relationships between projects and faculties, then a primary faculty for display. The research administrator objected that choosing a primary faculty had political meaning. The public-relations manager said the site could not show the same project three times. A project leader said the collaboration existed precisely because no faculty was primary.

We ended by creating a separate interdisciplinary category and copying several projects into faculty overview pages without changing the totals. The data model became less elegant and the organization became less offended.

At the small launch gathering, a dean clicked through the site and praised the university for making its research transparent. Behind him, two administrators disagreed quietly about a project that had been assigned to the wrong programme.

I watched visitors search, find entries and print pages. The system was useful. The categories remained temporary agreements made visible.

The invoice was paid within ten days, faster than customers who had known us for years.

The money covered hosting and part of the next payment round.

We did not receive another project from the university.

For months, I checked the site occasionally. Some entries changed. Others remained long after their end dates. The system worked. The responsibility moved around it.

In the accounts, the job appeared as a small success.

In memory, it became seventy-three pages of structure belonging to nobody.

* * *

# Quiet machines — 2000

The bubble first appeared to me as a room full of fans.

Ivo opened the secure door and let me carry one end of a server toward an empty rack. The machine belonged to a new customer whose press release described a European platform for distributed commerce. The server weighed twelve kilograms and contained nothing that explained the sentence.

“Third one this week,” Ivo said.

“For them?”

“For companies with maps in their logos.”

The hosting business had grown. New racks filled rooms that had once been storage. Connectivity costs rose. Customers asked for redundant power, multiple upstream providers and service guarantees written by lawyers. Some needed all of it. Others needed the ability to tell investors they had it.

From our office, the distinction was difficult to see. From inside the hosting rooms, it produced patterns.

One customer used two old machines continuously. Traffic rose every morning, fell at night and remained modest but persistent. Their invoices were paid. Their administrators called before making changes and apologized after mistakes.

Another customer installed twenty new servers, announced a launch and produced almost no traffic. Their invoices arrived late because the next funding round had not closed. They ordered another rack before paying for the first.

A third hosted a service used mainly by other Internet companies. Those companies used it because their investors expected growth, and the hosting customer used their contracts to justify its own valuation. Money moved through the circle faster than users.

I asked Ivo for traffic graphs.

“No.”

“I don’t need customer names.”

“You already know some of the names.”

“Aggregated traffic, then.”

“No.”

“Why?”

“Because they pay us to run machines, not to provide you with a theory.”

We were eating chips in the loading area while two of his partners unpacked switches. Ivo did not sound offended. He sounded as though he had answered a request for a key.

“I can see which racks are quiet,” I said.

“You can hear them. Quiet machines still make fan noise.”

“You know what I mean.”

“I know you are turning a corridor into evidence. Some customers are pre-launch. Some encrypt traffic. Some process data locally. Some are backups. A machine can matter without filling a bandwidth graph.”

“I know.”

“No, you know after I say it. Before I say it, you have a pattern you like.”

One of his partners laughed and offered me a chip.

I continued watching.

Not secretly. The physical facts were visible from ordinary work. Deliveries arrived. Racks filled. Upstream links expanded. Customer invoices became topics at lunch only when non-payment affected the host itself. I did not receive names or private figures. I noticed what anyone in the building could notice if they cared about the relationship between announcements and machines.

The public story said Internet use was growing rapidly.

That was true.

Our customers wanted websites. Real people used email, search engines, forums, news, games, banking and services that had not existed five years earlier. The hosting company’s aggregate traffic rose. The open Web was not a fiction hidden beneath the market. It was the real thing from which the market’s fiction borrowed credibility.

The mismatch was scale.

Companies bought capacity for users they did not yet have because investors valued future users more than current revenue. Network providers sold long contracts to hosting companies serving startups funded by investors who valued them according to infrastructure commitments. Each purchase proved demand to the next company in the chain.

The machines existed. The money existed. The users were expected later.

At dinner, I explained this to Renske for too long.

We were in her apartment. She had cooked. I had arrived with three pages of notes and placed them beside the plates without understanding that this turned dinner into a meeting.

“There is a loop,” I said. “Not everywhere. That is important. Some services are real and growing. But part of the growth is companies buying from one another because the purchases justify the valuations that fund the purchases.”

She ate while I drew arrows between hosting, bandwidth, equipment and investment.

“What happens when one stops?” she asked.

“The next cannot show the expected growth. Investors stop funding it. Then it stops buying from another. The loop unwinds.”

“When?”

“I don’t know.”

“Which company?”

“I don’t know.”

“How much of the market?”

“I don’t know.”

I put down the pen.

“You have discovered that some companies are spending money they have not earned,” she said.

“It is more structured than that.”

“I believe you. I’m asking what you plan to do with it.”

The question had been present before she asked.

I had opened a brokerage account several weeks earlier. The forms came from a Dutch bank and used words I understood only by reading the explanatory booklet twice. Shares were simple: buy part of a company and hope it became more valuable. Selling a share you did not own required borrowing it and could lose more money than I possessed.

The booklet also described warrants. A bank could issue a security whose value depended on another share or index. A put warrant rose if the underlying price fell below a specified level before a specified date. The most I could lose was what I paid for the warrant. The possible gain was larger if the market moved far enough and soon enough.

It was a machine made from an expectation.

“I could buy something that gains value if telecom and Internet infrastructure falls,” I said.

Renske stopped eating.

“With company money?”

“No. The reserve.”

“The reserve that became sixteen thousand after the loan?”

“Yes.”

“And the company still owes you another sixteen.”

“Yes.”

She pushed the notes away from her plate.

“Do the others know you are considering this?”

“Not yet.”

“Then your next diagram should be for them.”

I thought she was telling me not to do it.

“I am not asking permission.”

“I didn’t say you should. I said the machines you are using as evidence sit in a building you share with people, and the money exists beside a company where everyone has been deciding who can pay rent. That does not make it communal. It does make secrecy ugly.”

I told them the next day.

The conversation was worse than the payment meeting because no urgent bill forced an ending.

Koen called it gambling and wanted to know whether he could watch. Niels asked for the maximum loss, the expiry date, the underlying shares and whether the bank issuing the warrant could fail. Sander wanted to know why I thought a correct systems observation implied a correct market price. Bram asked whether I was hoping the customers we needed would collapse.

“No,” I said. “I think they may collapse whether I buy this or not.”

“He asked whether part of you wants the failures,” Niels said.

I tried again. “If the market falls, part of our work will disappear. The position could produce money at the same time.”

“For you,” Bram said.

“Yes.”

The word remained simple and did not improve through explanation.

Ivo refused to discuss it.

“I have not given you customer data,” he said. “Do not tell anybody I gave you customer data.”

“You didn’t.”

“Good. Then we do not need a conversation in which you persuade me of that.”

The pattern remained.

Machines arrived. Some stayed quiet. Announcements grew larger. Payments grew later. The market rose again after falls that looked like beginnings.

I began to believe I was early.

That was not the same as knowing I was right.

* * *

# The first position — November 2000

I placed the order by telephone because the bank’s website did not support the warrant.

The employee asked for the product code. I read it from the prospectus. It represented a put warrant linked to a basket of European telecommunications and network-equipment shares, with an expiry in the autumn of 2002. The strike price sat below the current level. If the basket remained high, the warrant would expire worthless. If it fell far enough, the warrant’s value could multiply.

“How many?” the employee asked.

I looked at the number I had written.

Eighteen thousand guilders would buy the position. It was more than half the remaining reserve and less than the company had owed its owners during the worst month. The comparison had no financial relevance and complete emotional relevance.

I ordered fewer.

The total became fifteen thousand, four hundred and sixty guilders including costs.

The employee repeated the risk statement. I could lose the entire investment. Warrants moved quickly. Liquidity was not guaranteed. The issuer provided prices under normal market conditions but did not promise I could sell whenever I wanted.

“I understand,” I said.

I did not understand in the way he meant. I understood each sentence and had never lived inside their consequences.

He placed the order.

For several minutes, nothing changed. Then the position appeared in my account as a line of numbers. The value was immediately lower than what I had paid because of the spread between buying and selling prices.

I had lost hundreds of guilders without the market moving.

Koen watched over my shoulder.

“That is efficient,” he said.

“I can still sell.”

“For less.”

“Yes.”

“So the first service provided by finance is regret.”

I closed the account screen and returned to work.

For the first week, the basket rose.

A telecommunications company announced a merger. An equipment supplier exceeded expectations. Analysts said network demand would continue because Internet traffic doubled repeatedly and mobile data had barely begun. Each statement contained enough truth to weaken my position.

The warrant lost a quarter of its value.

I stopped checking once a day and began checking several times. This produced more information and no additional control. The market opened while we worked. Prices changed while customers called. A favourable move could reverse during lunch.

Niels asked whether the position had a process.

“What do you mean?”

“At what loss do you sell? At what gain? Which fact proves your model wrong? You have written rules for every customer deployment. What are the rules here?”

“I’m still working them out.”

“You placed the order first.”

“The timing mattered.”

“It always does after the order.”

I wrote rules.

If the reserve’s position fell below half its original value, I would reconsider rather than automatically sell. If the infrastructure basket returned to its previous high because real utilization rose to match spending, the thesis was wrong. If companies continued ordering capacity while failing to pay existing invoices, the thesis remained. If the warrant doubled, I would recover the original stake and leave the rest.

The rules looked objective on paper. Every condition still required interpretation.

In January, the basket fell sharply. The warrant rose above its purchase price for the first time.

I sold nothing because the move seemed to confirm the pattern.

Then the basket recovered. The warrant fell again.

Renske asked how much it was worth while we waited for a train.

“About twelve thousand.”

“How much did you put in?”

“Fifteen.”

“So you have lost three.”

“On paper.”

“Can paper buy the tickets?”

“No.”

“Then it seems like a real category of loss.”

I began explaining intrinsic value, time value and volatility. She let me speak until the train arrived.

On board, she said, “I wasn’t asking how the number is calculated. I was asking what losing it is doing to you.”

I looked out at the platform moving away.

“It makes every new fact feel personal.”

“That sounds expensive.”

“It is.”

The company needed money again in February. A customer delayed a major project. Two smaller clients disappeared after their own investors withdrew. Niels presented the figures without mentioning the warrant.

I could have sold it for eleven thousand and loaned the money to the company. The position might later become worthless. The company’s need was immediate and shared.

I did not sell.

Instead I deferred my own payment, called three customers and helped Bram win a small maintenance contract. The company survived the month.

Nobody accused me directly. That was worse than an argument. The warrant existed silently beside every discussion of money.

Sander eventually said, “You are asking the market to prove you right while we live through the proof.”

“I’m not asking clients to fail.”

“No. You are just the only one here who gets paid if enough of them do.”

The words were accurate and incomplete. I had taken the position because the failures seemed likely, not because I wanted them. Its purpose was protection against a collapse that could damage all of us.

The protection belonged to me.

By spring, the telecom basket was falling again. The warrant doubled.

According to my rule, I should have sold enough to recover the stake.

I waited three days because the decline looked faster than before.

On the fourth day the issuer widened the spread. Selling would return less than the account screen suggested. I waited again.

The basket recovered part of the fall.

I sold enough to recover twelve thousand, not fifteen.

The remaining position was now funded mostly by its own gain. This felt safer than it was. I still watched it every day.

In the office, the market decline arrived as cancelled work, unpaid hosting and customers asking to reduce everything except their public confidence.

I had built a position against a story.

The story was beginning to break around people I knew.

* * *

# The second ending — 2001

The first ending had opened a border.

The second arrived as returned mail.

A customer’s envelope came back from an office park outside Amsterdam with **ADDRESSEE UNKNOWN** stamped across the window. We had sent the invoice twice and called the number until it was disconnected. Their website still ran on one of Ivo’s servers. The home page announced a partnership, an expansion into Germany and employment opportunities.

Nobody at the company answered email.

Ivo powered down the machine after the hosting bill reached three months.

The website disappeared.

For several hours, its address returned an error. Then the domain began showing an advertisement from the registrar. The company’s public future had vanished faster than the empty desks and unpaid contracts behind it.

This happened again with variations.

One client reduced a project from a complete site to a single page explaining that a launch had been postponed. Another asked us to continue working until the next funding round, offering shares in place of payment. A third stopped paying while continuing to issue press releases. A real, useful service lost its investor because the investor had lost money elsewhere. Two customers merged and kept the worse of their two websites because that company’s contract was harder to end.

The Web did not collapse.

It became harder to confuse with the companies that had claimed to embody it.

Traffic in the bank building continued rising while racks emptied. Email did not stop. Search did not stop. People did not return to paper because online valuations fell. The boring services remained: organisations publishing information, shops receiving orders, groups maintaining forums, small companies using systems because the systems saved work.

The hosting company removed machines that had once appeared to prove limitless demand. Empty rack units reappeared between the surviving customers.

Ivo said nothing when I noticed. He had been right that each quiet machine could mean something different. I had been right that some of them represented promises financing one another.

Neither fact helped carry the boxes out.

Our company survived by becoming less ambitious in public and more useful in private. We maintained old sites, repaired other suppliers’ work and accepted jobs too small for agencies that still had receptionists. Bram stopped using the phrase *strategic platform* in proposals. Sander built features customers would pay for now and kept architecture notes for futures they would not. Koen spent more time on support because failures produced invoices more reliably than vision did. Niels knew which clients would pay late before their project managers did.

The position rose.

I checked it less often once the gain became larger than any amount I had previously possessed. The number no longer behaved like money. It behaved like a measurement of disaster converted into my account.

In March, the warrant was worth sixty-eight thousand guilders.

I sold another part. The bank employee asked whether I wanted the proceeds transferred to savings or left available for investment.

“Savings.”

The word made the gain real.

I loaned the company twenty thousand.

The decision should have reduced the fracture. It did not.

The loan allowed us to pay debts and accept a project before its first instalment arrived. Everyone benefited. The company recorded the amount owed to me. My ability to help had become another way the asymmetry appeared.

Koen signed the loan agreement as co-owner and said, “Congratulations, you are now our bank.”

He meant it as a joke. Niels did not laugh.

Bram took me aside after the meeting.

“You know nobody thinks you should have let the company fail instead.”

“I know.”

“And nobody thinks the money should simply belong to us.”

“I know that too.”

“That doesn’t make it easy to watch you choose whether we continue.”

“I didn’t choose that alone. We still have customers.”

“You had the option not to put the money in. That is the choice I mean.”

He was trying to prevent resentment from becoming accusation. In doing so, he had to name the thing everyone else had avoided.

I said, “What would make it less unequal?”

“I don’t know. Perhaps nothing. Stop approaching this as though there must be a rule which produces the right feeling.”

That answer irritated me for days.

By summer, the warrant had risen far enough that daily movements exceeded our monthly office costs. A bad market day for telecommunications could make me more money than five people earned through work. A recovery could remove the same amount before lunch.

The scale separated cause from effort.

In the company, an invoice followed a chain I understood: someone needed work, we estimated, built, argued, delivered, waited and sometimes received payment. In the market, I held a coded claim issued by a bank. Thousands of decisions elsewhere altered its value. My insight mattered only because a larger system converted it into leverage.

I began selling in portions.

I sold too early after one fall and too late after another. Once, the bank failed to provide a price for forty minutes during a sharp move. I called and heard recorded music while the position lost more than the price of a car. When a person finally answered, the market had reversed enough that waiting benefited me. This did not make the system reliable.

By August, the cash and remaining warrant together were worth a little over three hundred thousand guilders.

Not wealth without limits. Enough to stop measuring life in the months until the next invoice. Enough to survive several years without salary. Enough to choose work for reasons other than immediate payment.

Enough to leave.

I did not leave.

That mattered less to the others than I expected. Remaining because I chose to was not the same as remaining because we depended on one another.

Renske noticed the change in ordinary places.

We were discussing a holiday we had postponed twice. I said we could go whenever her work allowed.

“What about the company?” she asked.

“They can manage without me for two weeks.”

“You never said that before.”

“It was not true before.”

“And now?”

“I can afford not to work.”

She looked at me across the kitchen table. “I meant the company, Pieter. Not your bank account.”

I stopped. The old response rose automatically: the company still needed architecture, customers still needed support, two weeks did not mean leaving. None of it answered what she had heard.

“Now I know I am there because I want to be,” I said.

“And they know you can stop wanting it.”

“Yes.”

She folded the travel brochure and set it aside. “I’m glad you have the choice. I am also trying to understand what it does to you.”

“I am the same person.”

“No one with a choice they did not have yesterday is exactly the same person.”

The difference became explicit during a proposal for a national cultural organization.

The project was large enough to stabilize the company for most of a year. It also required several months of work before the first meaningful payment. The customer said its procurement rules prevented a larger advance. Bram believed they were serious. Niels believed seriousness did not create cash. Sander wanted the work because it would justify building parts of the architecture we had postponed. Koen wanted to know whether the procurement rules also prevented the organization from paying its existing suppliers on time.

I said we could take the risk.

Niels looked at me across the table. “Who is *we* in that sentence?”

“The company.”

“The company does not have enough cash to finance three months.”

“I can increase the loan.”

“That is one answer. It is also why you think the risk is acceptable.”

“We would have the contract.”

“We had contracts with customers who disappeared.”

“This one is publicly funded.”

“So was the predecessor.”

The argument moved through estimates, payment schedules and staffing. Each time a number became dangerous, I could place private money beside it. The others could place only more months of their work.

Sander closed his notebook. “I want the project. I do not want to accept it because you can afford our mistakes.”

“It would not be a mistake if it works.”

“That sentence is why nobody wants you deciding alone.”

“I am not deciding alone.”

“You are changing the consequences until the decision becomes easier for you than for us.”

Bram asked for a break. Nobody took one.

Koen stood by the window, looking down at the loading area. “When we started, Pieter could lose more money than the rest of us because he had the reserve. Now he can lose more money and still lose less.”

“That is not my fault.”

“No. But it is our company.”

The pronouns had stopped lining up.

We declined the project under the proposed payment terms. Bram negotiated a smaller first phase with a real advance. The customer accepted after two weeks of claiming it was impossible.

The compromise was good. It also established that my money could not silently become the company’s risk model.

After the meeting, Niels changed the financial projections. He added a column showing company exposure without owner loans.

“What is that for?” I asked.

“So we can still see what the company can do when you are not the answer.”

I wanted to object that I remained part of the company. Instead I helped him check the formulas.

The new column became permanent.

In September, we were in the office when someone called from the hosting company and told us to turn on the television.

The first image showed smoke from a building in New York. We did not yet know what had happened. The presenter did not know. A second aircraft struck while we watched.

Nobody in the room spoke for several seconds.

The telephone rang. Everyone looked at it without moving until Bram answered. A customer wanted to know whether we expected the Internet to fail. Their American parent company had stopped answering calls. Bram said the network was functioning and that we had no information beyond the news. The customer asked whether they should take their website offline. He told them not to turn uncertainty into another outage.

Other calls followed. One client had employees in New York. Another wanted a black banner placed on its home page before anyone had agreed on the wording. The hosting company checked transatlantic routes and power as though a physical inspection might make the event smaller.

I called Anke in the afternoon.

She answered with the television audible behind her. Her children were old enough now to understand that the adults were frightened and young enough to keep asking whether the planes would come to the Netherlands.

“Do you know anything?” she asked.

“No more than you.”

“You usually know where information comes from.”

“Not this information.”

We listened to the same broadcast through two telephones. It was the first time since Berlin that she did not ask whether I was safe. The danger had no location we could use.

“Call later,” she said. “Even if nothing changes.”

“I will.”

The day acquired facts slowly and then too quickly. Hijacked planes. Towers. Washington. People trapped. Rumours of more aircraft. Borders and markets closing. Images repeated before language could contain them.

I did not understand it sooner than anyone else.

I had no pattern that made it legible. The market position did not become an explanation. The collapse of telecommunications valuations had not predicted men boarding aircraft. A system could contain one instability and remain blind to another arriving through a different human history.

The warrant rose sharply after markets reopened.

I hated seeing the number.

That did not prevent me understanding what it meant.

I sold most of the remaining position over the following weeks. The decision was partly financial: volatility had become extreme, the issuer’s pricing unreliable, and the original thesis mixed with a catastrophe outside it. It was also emotional. Every gain now felt attached to an event I had neither predicted nor wanted, even though the instrument still depended on the same companies and prices as before.

The exit was imperfect.

Had I waited longer, some parts would have been worth more. Other parts would have lost value as expiry approached and markets recovered. I could reconstruct better decisions afterward. At the time, converting the claim into cash felt like leaving a room whose rules had changed while I was inside it.

After costs and losses along the way, I had enough for independence but not enough to become the person newspapers call wealthy without qualification.

I told the company the final amount.

We met around the office table after work. Niels had prepared the ordinary accounts first. Customer receipts, debts, loans, unpaid owner balances. Only after finishing did he close that folder and ask about my position.

I gave them the figures.

Koen whistled.

Sander asked how much of it came after September. I answered. Bram asked what I intended to do. I said I would leave enough in safe accounts to live for several years, keep the loans to the company in place and perhaps invest in other things later.

“Other positions?” Koen asked.

“Not like this.”

“You say that now.”

“I say it because I do not know whether I was good or fortunate.”

Sander looked at me. “You were both.”

It was the most generous answer in the room and not a comforting one.

Niels said, “The company still owes you thirty-six thousand, including the newer loan.”

“That can wait.”

“You can say that more easily now.”

“Yes.”

He nodded. The acknowledgement mattered, though I did not know what it repaired.

Bram opened a bottle of wine someone had given us after a project. We drank from office mugs because nobody could find five clean glasses.

Koen raised his mug.

“To the first bastard who became rich by correctly predicting that our customers would stop paying us.”

The line produced laughter because it was cruel, affectionate and close enough to everyone’s fear.

I raised mine too.

The wine was bad.

For several minutes the old group returned. We insulted the bank, the warrant code, the customers, the hosting logos and my inability to read a prospectus without turning it into an architecture diagram.

Then a client called about a broken form.

Koen answered.

I watched him work through the problem and understood that, if the client never paid, his rent would still care.

Mine would not.

The second world ended without a crowd in the street.

It ended through offices emptying, servers going dark, invoices returning, and a number in my account becoming large enough to separate me from the people who had shown me the pattern.

* * *

# Financial wizard — 2002

The journalist wanted to photograph me beside the servers.

I told him they were not ours.

“That’s fine,” he said. “They represent the Internet.”

“They represent Ivo’s hosting company.”

“We’ll mention that in the caption.”

Ivo refused access to the secure rooms. The photograph was taken in the corridor outside our office, where one locked door and a strip of server-room window appeared behind my shoulder. Bram, carrying a monitor from the loading area, crossed the frame during the first attempt.

The photographer asked him to wait.

The second photograph contained only me.

The article was for a regional business magazine. A customer had mentioned my market gain during an interview about surviving the dot-com collapse. The journalist called because the story combined three things his editor liked: a young technology entrepreneur, the failure of fashionable Internet companies, and somebody who had profited by seeing it first.

I tried to correct the categories before the interview began.

“I was not an entrepreneur when I made the system,” I said. “I worked for another company. This company began after that one failed.”

“Was the failure part of what taught you to recognize the bubble?”

“Not directly.”

“But you had seen a technology company collapse.”

“Yes, for different reasons.”

“And then you founded this one.”

“The legal company already existed because I needed to send an invoice. The others joined as owners after the bankruptcy.”

He wrote something down.

“How many employees?”

“Five owners.”

“No employees?”

“We all work here.”

“So five staff, including you.”

“That is true, but it removes the point.”

“What point?”

I began explaining shared ownership, unpaid balances and why the company had survived by deciding who needed cash. He listened with professional patience and asked which telecommunications companies I had shorted.

“I did not short individual companies. I bought put warrants on a basket.”

“Can you explain that for readers?”

I did.

He asked how I knew the market would fall.

“I didn’t know. I saw that some infrastructure demand was being financed by companies buying from one another before they had users. The hosting people saw the machines. My partners saw the customers. I put those observations into one position.”

“So you saw the pattern.”

“Yes, but not the timing. I was early, wrong several times and nearly sold.”

“How much did you make?”

I gave him a range rather than the exact number.

“Enough not to work?”

“For a while.”

“But you’re still here.”

“Yes.”

“Why?”

The honest answer contained friendship, obligation, unfinished software, pride, fear of what leaving would mean, and the fact that I still liked changing systems whose boundaries I understood.

“The work is interesting,” I said.

Bram was sitting at the other end of the table. He did not look up, but I heard the silence he left for me.

“And it belongs to all of us,” I added.

The journalist wrote that down too.

The article appeared three weeks later.

The headline read:

## THE FINANCIAL WIZARD OF THE WEB

The opening paragraph described me as a hacker-turned-entrepreneur who had anticipated the collapse of Internet infrastructure companies and used the proceeds to protect his young software firm. It said I had built the company around an open-source system after my former employer failed. It mentioned my partners in the fourth paragraph and the hosting company near the end.

Nothing in the article was entirely false.

The sequence had been compressed until uncertainty became foresight and collective observation became my eye for hidden structure. The architecture fee vanished. The reserve became savings. The months of checking prices, the early losses, the company’s loans and the decision to sell after September became one clean act of prediction.

The photograph showed me alone outside the server room.

Koen taped the article to the office door.

He added **Pieter the Wizard** beneath the headline in marker, matching the title from Underworld as closely as he could remember it.

For the first morning, everyone used the word.

“Wizard, printer’s broken.”

“Wizard, Veldhuis still hasn’t paid.”

“Wizard, can your powers locate the coffee filters?”

The joke belonged to us again.

Then the calls began.

A bank that had ignored our request for a small credit facility returned Bram’s call. A prospective client asked whether I would attend its first meeting because the director had read the profile. A local businessman wanted advice about shares and became disappointed when I refused. Someone invited me to speak about the future of Internet companies at an event whose organizers had never heard of our software.

The first client meeting after publication made the change visible.

We had spoken to the same organization six months earlier. Then, the director had arrived late, left technical questions to a junior employee and ended the meeting before we reached the architecture. This time he was waiting when we entered. The magazine lay folded beside his notebook.

“I read about your prediction,” he said to me before Bram had finished the introductions. “Interesting times.”

“I predicted one part of them badly enough to be frightened for a year.”

He smiled as though modesty confirmed the profile.

During the presentation, he directed questions to me that belonged to Sander’s design and Bram’s understanding of the organization. I redirected them. They returned.

When Sander explained how the content model would support several departments, the director looked at me for confirmation. I said, “It is his design.”

The director nodded to Sander and then asked me whether I thought the Web would survive the crash.

“The Web is not the companies that crashed,” I said.

He wrote the sentence down.

On the way back, Bram said, “That meeting went well.”

“They ignored half the team.”

“They ignored half the team last time too. This time they may buy something.”

“That does not improve it.”

“No. It makes the problem useful.”

We won the work.

The label performed work before I learned how to use it.

People waited while I answered. Questions arrived as though I possessed the hidden version behind public events. When I said I did not know, they heard restraint rather than ignorance. When I described uncertainty, they heard sophistication.

At lunch, Niels placed the magazine beside the accounts.

“They say your investment protected the company.”

“It did, partly.”

“They do not mention that the company lent you the environment from which the idea came.”

“The company did not lend it to me.”

“I know. That is why the sentence would have been difficult to write.”

Sander turned the magazine around and studied the photograph.

“At least they did not put a crystal ball on the table.”

Bram said nothing.

Later, I found him carrying the monitor again. It had been repaired and was going back to a customer.

“You were in the first photograph,” I said.

“I know.”

“The photographer asked you to move.”

“I was there.”

“I could ask them for another picture online.”

He shifted the monitor against his chest. “That would make the photograph more accurate and the story would remain the story.”

“What do you want me to do?”

“Use it. It brings us work.”

He walked toward the loading entrance.

The article remained taped to the office door. From the corridor, the headline was readable before our company name.

Koen’s handwritten addition sat beneath it.

The first wizard had been a title inside a world I helped build. It meant I could create rooms, repair objects and make mistakes that affected everyone in them.

The new one opened doors before I reached them.
