# English patch changelog

## v1.4-beta.1

- Replaced the eight element letters in the enemy data window and Monster Book with matching symbols. Battle icons have a gap between them, and the Monster Book uses hand-drawn 16×16 symbols inside the original colored discs.
- Kept enemy attributes, damage calculations and gameplay unchanged. The README includes a guide to the eight symbols.

## v1.3

Reviewed all 4,959 script entries against the Japanese game and revised 348 since v1.2. This count includes the earlier terminology corrections and the final line-by-line pass. Changes to equipment, enemies, profiles and artes are additional.

### Story and dialogue

- Restored omitted details about the two timelines, the 100-day gap, the Sealing Keys, the transfer device and the heroes' motives.
- Restored insults, innuendo and references to death where the English softened the original. Reworked the duck and leek joke, the curry pun, the rock-paper-scissors exchange and other wordplay.
- Revised character voices and forms of address. Corrected the wording of the Dwarven Vows, Shileska Freedom Army, the Miacis salute, Craymel Artes and the Donies flower.
- Clarified victory conditions, team orders, healing range, wire order, devices and sound and voice cues. Restored missing destinations and character names in town labels.
- Retained Julio and Caro as editable defaults. No gameplay changes.

### Items, characters and menus

- Renamed Reonoa Lexicon to Leonoa Encyclopedia, Correine's Pot to Colain's Pot, Dhaos Emblem to Derris Emblem, Battle Axe to Bloody Axe, Miracle Locket to Miracle Pendant and Aether to Ether.
- Restored Blue Crystal Rod and Red Crystal Rod. Inventory labels use BC Rod and RC Rod. Updated the Miacis Badge, World of One and costume descriptions, plus the corresponding short shop labels.
- Aligned the names Ami, KOS-MOS and Yggdrasill across the relevant screens. Corrected Philia's priestess title and Keele's Craymel Artes terminology. Some labels remain abbreviated to fit.

### Enemies and artes

- Replaced Owfish, Laukamar, Carvadile, Salorisa, Spirium and ProseHare with Owlfish, Lakamar, Carvadole, Fungus, Spirillum and Pink Hopper. The monster book spells out Pink Hopper, abbreviated to PinkHoppr in battle.
- Updated Rapid Rabbit, Egg Bear, Firebird, Seaspin, Firebug, Direwolf, Hellkite, Woods Worm and Mountworm in the compact enemy list.
- Expanded Eternal Finality and Indignation Judgment in battle. Corrected Fierce Demon Fang, Power Seal Pinion and its effect text, the Hopping Jababa menu label and Boar, Deer, Butterfly.

### Complete script changes — spoilers

<details>
<summary>Show all 348 changes, including late missions and endings</summary>

The first column gives the Japanese ROM text offset in hexadecimal. Line breaks show the in-game wrapping. %k marks a page wait. @B, @G and @D stand for the entered names.

| Offset | v1.2 | v1.3 |
| --- | --- | --- |
| 149078 | Rest easy, Lady Elrane.<br>Everything's going to plan.%k<br>My men lured the boy away.<br>He'll be late. | Rest easy, Lady Elrane! It's<br>all going according to plan.%k<br>My men lured that brat<br>away. He'll be late. |
| 149328 | Cheer up. You should've seen<br>Lloyd and the others at first. | Cheer up. Lloyd and his friends<br>were a sorry sight at first, too. |
| 149810 | What luck! My students can use<br>costumes to take on any job! | What luck! My students are<br>Mimics! They can take on any job! |
| 1ad1d0 | Rewrite history?! | Change entire worlds?<br>Rewrite history?! |
| 1ad0dc | Our technology is centuries<br>behind theirs. | ...is simply impossible<br>with today's technology. |
| 1ad074 | So we just sit here and watch<br>them tear history apart?! | So we just sit by and watch them<br>wreck worlds and rewrite history?! |
| 1ac6f4 | History Rescue Squad,<br>move out! | World and History<br>Rescue Squad, move out! |
| 1b815c | The weird part is the scene at the<br>ruins in the new Destiny legend. | Something's off at Encounter<br>Ruins in the new Destiny legend. |
| 148f50 | Huh?%k Y-yes, of course!<br>If the boy of destiny...%k<br>If Kyle misses Reala's awakening,<br>all will be as you wish! | Huh?%k<br>Y-yes, of course! If<br>the boy of destiny...%k<br>If Kyle misses Reala's awakening,<br>you'll have your way, Lady Elrane! |
| 14947c | Rookies like us, giving heroes<br>orders? I'd love to, but... | Rookies like us giving heroes orders?<br>I'd love to, but can we do it? |
| 149dac | I must save this world<br>with my own hands.%k<br>For the sake of this world and<br>its people, it must be so. | I must save this world<br>with my own hands.%k<br>For the world and its people,<br>no one can change that destiny. |
| 1aad20 | Good morn... | Oh, Professor! Good morn... |
| 1bac84 | Hi, @B! Hi, @G!<br>You first, @B. | Hi, @B, @G!<br>Here, you first, @B. |
| 14ac58 | Um, could we ask a future hero<br>for a favor? Come with us! | Um, great hero of tomorrow? Would<br>you do us a favor and come along? |
| 14a1dc | Come on, Pa! Quit dawdling!<br>While she's laughing her head off... | Get moving, Pa! While that<br>idiot's still cackling her head off... |
| 147f2c | Break the rock? | Use Rock Breaker? |
| 1bb450 | Hero guys are simple. One wink<br>from you and they're done for! | Most male heroes are simple. Your<br>sex appeal will floor them, Naomi! |
| 1bb9e0 | ...Isn't it too late already?<br>You're always too late, Sheriff. | ...Too late already? You're<br>always too late, Sheriff Coburn. |
| 185a9c | So Kyle and Reala met,<br>and Kyle's our friend! How's that? | Kyle and Reala met, and<br>Kyle joined us! How's that? |
| 112250 | Find the key to the next floor. | Find the key and go up a floor. |
| 1baa00 | I'll use the @D's secret<br>trick to change timelines... | I'll use the @D's forbidden<br>trick to switch timelines... |
| 1ba97c | Let's pretend I used<br>the @D's secret trick... | Let's pretend I used the<br>@D's forbidden trick... |
| 14af58 | I think he's probably deeper<br>in the ruins... | Dr. White's probably farther<br>inside the ruins, though... |
| 14b3dc | But someone gouged out the eyes.<br>They must have been rubies. | But the eyes have been gouged<br>out. Probably rubies or something. |
| 14ba5c | Did I mention it? I found the<br>@D II four floors down. | Did I tell you? I found the<br>@D II on B4 here. |
| 14b9fc | Four floors down?!<br>So... was the II there? | B4?! So... was the<br>second ship there? |
| 1b9950 | "The device can travel from the<br>present to another time and back." | "The device can take us to another<br>time and place and back again." |
| 1b95ac | "The petrifying ray slows time<br>around its target to almost zero." | "The petrifying ray gun all but<br>stops time around its target." |
| 1b9438 | "The demon king turned out to be<br>immortal! So we sealed him away..." | "The demon king was immortal! They<br>had no choice but to seal him away." |
| 1b91e4 | "So that no one breaks the seal,<br>each of the Sealing Keys..." | "To keep the demon king sealed,<br>each of the Sealing Keys..." |
| 1b91a4 | "...will be taken to a separate world.<br>Then we seal the device as well." | "...goes by transfer device to a new<br>world. Then we seal the device." |
| 1b8e2c | "The new tablet says one young man<br>and woman did volunteer to go." | "The new tablet says only a young<br>man and woman volunteered." |
| 1b7d14 | Poor Philia. She only just stopped<br>being stone early in the story. | Poor Philia! She only just had<br>the petrification spell lifted. |
| 1b7b40 | They say the legend of Symphonia<br>is going strange this time! | Now the Symphonia legend's<br>starting to change too?! |
| 1b686c | What's wrong? Did they cut out<br>@B again? Let me see... | Did they cut @B's heroic<br>deeds again? Let me see... |
| 1b6760 | Oh... They must have mixed us up.<br>It was us from 100 days ahead. | Oh, a mix-up... It was the two of<br>us from 100 days ahead who died. |
| 1b65f8 | "However many the craymel mages<br>felled, there were always more." | "No matter how many monsters the<br>Craymel mages slew, more came." |
| 1b6474 | "...descending from another world<br>with two guardian angels." | "...from another world with two<br>guardian angels, a boy and a girl." |
| 1b63b8 | Well, it's an honor to be a<br>goddess's guardian angels. Ha ha... | Well, it's an honor to serve as<br>her guardian angels. Ha ha... |
| 1b5e48 | You can't leave a legend about<br>friends fighting each other. | What legend would tell of friends<br>foolish enough to fight each other? |
| 1b5c90 | "...vanished in the raging fire."<br>...This is really serious. | "...vanished amid heavy shelling."<br>...This is really serious. |
| 1b5c58 | Hey, I'm normal, right? I'm not<br>some fiend or weirdo, am I?! | Right? I'm normal, aren't I? I'm<br>not some fiend or pervert, am I?! |
| 1b5a0c | "The remote tribe believed their<br>festival needed a girl to sacrifice." | "Barbarians on the frontier believed<br>they had to sacrifice a girl." |
| 1b59cc | "And so the tribe carried off<br>Chelsea, one of the heroes." | "They kidnapped Chelsea, one<br>of the heroes, for their festival." |
| 1b5820 | Let me see... "The heroes jumped<br>into the tribe's festival and..." | Let me see... "The heroes joined<br>the barbarians' festival and..." |
| 1b5174 | I bet it goes, "Two master thieves,<br>@B and @G..." | Like, "Thieves @B and<br>@G hit the gods' vault." |
| 1be1a4 | Untold Legend | Unfinished Tale |
| 185c34 | There's more to teach you, but<br>yesterday was my last as escort. | I have more to teach you, but<br>yesterday I led you for the last time. |
| 14be68 | Lord Barbatos! You do remember<br>your promise for saving you, right? | Lord Barbatos! Remember what<br>you promised when we saved you? |
| 14bdac | If a mere lens can quench my<br>thirst, it's a small price! | If a mere Lens can quench<br>my thirst, it's a small price! |
| 14bd2c | Add our new Rock-Solid Ray<br>to your power, and...%k<br>You'll be a croc with a club! Sit back<br>like a raccoon on a big ship and... | Add our new Rock-Solid Ray to<br>your power, Lord Barbatos, and...%k<br>A croc with a club! A cat with<br>a remora! A raccoon on a big ship! |
| 14c078 | So this is the Atamoni Temple,<br>where the giant lens is enshrined... | So this is the Atamoni Temple,<br>where the giant Lens is enshrined... |
| 14c03c | The Professor said three big<br>doors are blocking the way. | The professor said three big<br>doors are blocking the way. |
| 14c6e4 | That's what I call leaving<br>no stone unturned! | Now that's a look of<br>regret set in stone! |
| 14ca54 | We're on our way to punish a thief<br>who's after the Eye of Atamoni. | We're off to teach those thieves<br>after the Eye of Atamoni a lesson. |
| 14cdf4 | ...has only one shot left, so be<br>ready to burn your bridges first! | ...has one shot left. Test that<br>stone bridge till it breaks! |
| 1ba4ac | Don't worry. We'll think of<br>what to do next tonight. | Don't worry. We'll<br>work out a plan tonight. |
| 14d82c | Oh, yeah! The Professor said two<br>heroes might've come to this world! | Oh, right! The professor said two<br>heroes may have come to this world! |
| 1aa73c | We won't know if history changed<br>until we see the results. | How can they tell if history<br>changed without seeing who won? |
| 186248 | A century... With the @D,<br>we'd be back before prayers end. | A century... The @D<br>could go and return during prayers. |
| 186210 | And catching them is a piece of cake.<br>Let's go get it back! | But we can follow them before<br>breakfast! Let's get it back! |
| 186480 | It's good to see who you're fighting<br>for. It gives me strength! | Seeing who I'm protecting gives<br>me strength for tomorrow's fight! |
| 1afa40 | Many enemies fly over the water.<br>Watch where they are and move. | Many foes fly over water. Watch<br>their positions and movements. |
| 14ebc8 | Two heroes are being held here<br>somewhere, right? | Two heroes are being held in these<br>underground waterways, right? |
| 14ef24 | Don't let that face fool you.<br>His hands wander, and his eyes, too. | Don't let that face fool you.<br>He's a thief and a womanizer! |
| 14f008 | N-No, you've got it wrong!<br>This is just a costume... | N-No! That's not it! This is<br>what's called a Mimic costume... |
| 14f648 | You're the one who'll remember this!%k<br>You've made Arche Klein mad,<br>and I'll make you regret it! | You'd better remember this!%k<br>I'll make you regret the day<br>you made an enemy of Arche! |
| 186e70 | Romance won't fill your stomach.<br>Only your heart, at best. | Romance won't fill out your<br>belly. Your chest, maybe. |
| 18719c | The Professors say the enemy's out<br>to rewrite the legends... How odd. | Both professors say the enemy aims<br>to rewrite the legends... How odd. |
| 1aa4e8 | Then bring some orange sauce<br>when you come. Good night! | Then bring a leek on your back<br>when you come! Good night! |
| 1aa438 | Aww, I was just dreaming<br>about a delicious roast duck! | Aww, I was just dreaming<br>about a delicious duck dinner! |
| 14fc7c | I, don't, knooow!<br>Not till we try... | I dooon't knooow! Until we try... |
| 14fc3c | I, don't, knooow!%k<br>Yeah, of course.<br>All teams, chaaarge! | I dooon't knooow!%k<br>Right, of course! All teams, chaaarge! |
| 150358 | Argh, they're getting away again?!<br>Everyone, catch them! | Damn it, they're getting away<br>again?! Everyone, catch them! |
| 150510 | Your commanders are no good.<br>They lean too hard on the heroes. | Your commanders rely too much<br>on each hero's strength. Pathetic! |
| 1aa3a0 | But... weren't they taking orders<br>from Pony and Klyte, of all people? | But... weren't they sucking up<br>to Pony and Klyte, of all people? |
| 1afa08 | Monsters shaped like a man and a<br>woman have appeared on B2F. | Monsters shaped like a man and a<br>woman appeared in Remi Ruins B2. |
| 1507c8 | @0 activated<br>the device. | @0 activated the device ahead. |
| 150c28 | This lost lamb wouldn't be a crude,<br>foul-mouthed, hopeless archer, hm? | This lost soul wouldn't be a rude,<br>foul-mouthed, lousy hunter, hm? |
| 150d2c | Because it's a place like this.<br>He can't meet her in our world. | Precisely. He can't see her<br>in the world of the living anymore... |
| 1513b8 | Rutee! Don't you know me?!<br>I'm sorry I took so long. | Rutee! Do you recognize me?!<br>I'm sorry I took so long. |
| 15201c | Fight beside whoever suits you.<br>It's Operation One-Man Barricade! | Team up to make the most of your<br>skills! Operation One-Man Barricade! |
| 1522a8 | So this is the palace born of human<br>despair, from the Eternia legend? | Is this the maze born of human<br>despair in the Eternia legend? |
| 153864 | If you can't beat two heroes at our<br>level, you've got a long way to go. | Can't beat two heroes at this level?<br>You've got a long way to go. |
| 153a24 | The Rebirth Gate, which rules human<br>life and death... So it's real. | The Rebirth Gate rules life and<br>death... I never thought it was real. |
| 153f0c | Ah, someone's coming!<br>Let's see, that guy is...%k<br>...the new Destiny's mystery hero!<br>More popular than its lead... | Ah, someone's coming!<br>Let's see, that guy is...%k<br>...the new Destiny legend's mystery<br>hero! More popular than its lead... |
| 154680 | Eeeek! Somebody save me,<br>my handsome knight! | Eeeek! Save me,<br>my handsome knight! |
| 154904 | Beep beep. All personnel evacuate.<br>Beep beep. All personnel evacuate. | Beep beep. All hands, evacuate now!<br>Beep beep. All hands, evacuate now! |
| 154e54 | Everyone? Huh, wait... What about<br>those scientists we met? | Everyone? Wait... What about those<br>scholars we met along the way? |
| 154dc8 | So what was it this time?! What did<br>you steal before you ran off?! | So what was it this time?! What<br>did those two make off with?! |
| 155018 | We ditch the heroes here, and two<br>@Ds mean twice the work! | Ditch those heroes! We'll get more<br>done with two @D ships. |
| 156cd8 | Victims should join hands! As they<br>say, "A foe in need is a friend!" | Fellow victims, join hands!<br>"Yesterday's foe is a handy friend!" |
| 156c90 | Let's hand them to the sheriff.<br>From tomorrow, it's interrogation! | Let's turn them over to the sheriff.<br>Tomorrow we grill them! |
| 156c4c | A tough one! OK, as usual, we copy<br>the tablet and go back to town. | Grill 'em good! Let's copy the<br>tablet as usual and head back. |
| 15710c | I'll stay here and<br>look after your recovery. | I'll stay here and heal everyone. |
| 1570cc | On this map, any team next to Mint<br>recovers everyone's HP. | Every member of a team beside<br>Mint regains HP on this map. |
| 157558 | Phew, that was close.%k<br>My friends are holed up in the<br>vault deep in the forest, but... | Phew, you saved me!%k<br>My friends holed up in the forest<br>vault. They were dead set on it... |
| 158308 | Wow! So this is the Katz village!<br>I feel so happy just being here! | Wow! So this is Katz Village!<br>I feel so happy just being here! |
| 159254 | Exactly. Nice instincts. And a<br>hundred days from now, you two... | Right. Good instincts! As for the two<br>of you from 100 days ahead... |
| 15921c | ...were finished off by us. Now<br>you're napping under that stone. | ...we killed them with our own hands.<br>Now they sleep under that stone. |
| 159cec | The copiers are the things that go<br>beep. Even you can spot them, right? | The copiers are the things going<br>beep beep. Even you can spot them! |
| 15a298 | When I hack it with my own super<br>computer, Mr. Analyzer II Mk. II... | With my own pocket supercomputer,<br>Mr. Analyzer II Mk. II... |
| 15a25c | ...it'll shut down<br>in just two turns! | ...I can hack this thing and shut<br>it down in just two turns! |
| 15a938 | I mean thank my super computer,<br>Mr. Analyzer II Mk. II. And me. | Thank my pocket supercomputer,<br>Mr. Analyzer II Mk. II. And me. |
| 15afbc | ...someone steal Celestia's<br>precious Craymel Cage! | ...elsewhere, someone steal<br>Celestia's precious Craymel Cage! |
| 15b2e8 | A world that craves matter and<br>swirls with greed deserves no life. | A world consumed by greed for<br>material things has no right to exist. |
| 15b954 | You've gotta be kidding me! Who<br>put such a pain of a thing here?! | You've gotta be kidding! Who<br>put that damn contraption here?! |
| 15beec | Even if you say that... | That's easy for you to say... |
| 15c350 | Easy, easy! Um, we cut the cords<br>in order: red, blue, yellow, right? | Easy! Um, cut the wires in order.<br>Red, blue, yellow... right? |
| 15c648 | Then... the fakes we beat were<br>beaten... by fakes, too??? | Wait... The losers were fakes, and<br>so were the ones who beat them?! |
| 15d3bc | In short, we cast all we like, and<br>you get to watch and suck a thumb! | We can cast all we want,<br>while you just watch in envy! |
| 15dfec | Listen. According to my detailed<br>observations, the disturbance... | Listen. My observations show<br>that the disruption of spacetime... |
| 15e1f8 | Now, I'll let you taste what I<br>learned from the red monster! | Now for a little taste of my<br>research on the red monsters! |
| 15e9d0 | I'll see how much you've grown<br>with this sword! | My blade will tell me<br>how far you've come! |
| 15eb88 | Justice and love always win! | Justice and love will always win! |
| 15eda0 | Colette, you like Lloyd, so I guess<br>of course you'd be on his side. | Well, Colette, you like Lloyd,<br>so of course you'd take his side. |
| 15f1e0 | You cheaters! What are<br>you two after?! | You lousy fraud!<br>What are you two after?! |
| 15fcec | It's those two! Let's<br>catch them and make them talk! | It's those two! I'll catch<br>them and make them pay! |
| 160808 | You villains, plotting to<br>abuse magitechnology! | You villains! You plot<br>to misuse magitech! |
| 160b20 | Wh-Whoa! I take it back, I'm<br>not dying for some science! | A-Aah! I take it back!<br>I'm not dying for science! |
| 16109c | Don't tell me Suzu goes missing<br>because the me in a hundred days... | Did Suzu go missing because<br>the me from 100 days ahead...? |
| 161074 | D-Don't say such<br>unlucky things! | D-Don't jinx it! |
| 161054 | I will not give it to you,<br>though it cost me my life... | I won't let you have it,<br>even if it costs me my life... |
| 161664 | You who defile this holy ground,<br>merciless punishment awaits you! | Defilers of this holy ground,<br>face the merciless wrath of heaven! |
| 161bd0 | Watch your strength and let's<br>keep moving, brrr... | Keep an eye on your<br>HP as we go. Brrr... |
| 16260c | Remember when we had two weeks<br>of rain, and @B's undies... | Remember when @B's<br>undies piled up in two weeks of rain... |
| 1625d4 | ...grew pink mushrooms? It's a<br>lot better than that. | ...and grew pink mushrooms?<br>This is a lot better than that. |
| 162a04 | What's going on?!<br>A... coliseum? | What's this?! The Fighting<br>Spirit... Coliseum? |
| 162818 | And nooow, the match of the age!<br>Bruiser versus @B! | The match of the century! Team<br>Bruiser vs. Team @B! |
| 16349c | They'll go for the Departure Key<br>in the vaults... | My trusty challengers are after<br>the Departure Key in the vaults... |
| 1637d8 | So we check every<br>chest in the vaults... | Anyway, if we grab all the<br>treasure chests in the vaults... |
| 1637b8 | ...and if we get it first, we win. | ...before they do, we win! |
| 163aa4 | My greatest hits are<br>ready any time, baby! | I'm always ready to play<br>a Karyl number, baby! |
| 163e18 | Hmm. They do say to help<br>others in their time of need... | Hmm. They do say we should<br>help each other in times of need... |
| 164780 | Today you're playing a<br>treasure hunting game with me! | Today you're up against<br>me in a treasure hunt! |
| 1646f4 | If the one I beat is a dud,<br>I'll signal with this sound. | If I beat a dud, I'll signal with<br>this sound and my voice. |
| 1646b8 | And when I get the Future Key,<br>it'll be this sound! | And if I get the Future Key,<br>you'll hear this sound and my voice! |
| 16540c | Um, then let me introduce<br>myself, too. I'm Geni... | Um, let me introduce<br>myself again. I'm Geni... |
| 165528 | You may look like someone I<br>know, but you are the enemy. | Even disguised as someone I<br>know, you're clearly the enemy. |
| 165810 | Hahaha. Just as you talk with<br>the trees in the forest... | Hahaha. Just as you talk<br>to the forest trees, Chelsea... |
| 165f18 | Don't talk about people like<br>they're some rare animal! | Don't talk about me like<br>I'm some rare animal! |
| 1663bc | Quick, quick, quickie! | Qu-Qu-Quick! Quickie! |
| 1662fc | Quick, quickie! | Quick! Quickie! |
| 166804 | Alicia?! No, you're her<br>sister, Presea... | Alicia?! No, her older sister, Presea... |
| 1667e0 | Of course. I killed Alicia<br>with my own hands... | Of course. Alicia... With<br>my own two hands, I... |
| 1667b0 | ...If you suffer, Regal, my<br>dead sister will be sad. | ...Regal, seeing you suffer<br>would sadden my late sister. |
| 166738 | So I want to walk to the future<br>on my own feet, by my own will. | So I want to walk into the future on<br>my own two feet, by my own choice. |
| 166edc | Eeek! I'm not @G, but<br>tomorrow really is tougher! | Yikes! To borrow @G's<br>words, tomorrow really is tougher! |
| 167004 | Yggdrasil? The sister-obsessed<br>guy from the Symphonia legend?! | Yggdrasill? The sister-obsessed<br>guy from the Symphonia legend?! |
| 167178 | Yggdrasil!<br>Why are you here?! | Yggdrasill!<br>Why are you here?! |
| 1672d4 | Yggdrasil!<br>What are you doing here?! | Yggdrasill!<br>What are you doing here?! |
| 16755c | Now we wait for @G.<br>But how long do we wait? | Now we wait for @G's<br>signal. But how long will that take? |
| 168038 | It's too late to ask that now!<br>Put your finger on the A Button! | A bit late to ask now!<br>Finger on the A Button, ready? |
| 168364 | Well, a girl should always be a<br>little late for a date. | Oh, a girl plans to be<br>a little late for a date! |
| 168ab4 | @B, Suzu comes first.<br>Let's go back to town for now. | @B, let's tend to Suzu<br>first. Back to town for now! |
| 169320 | I was raised on those words.<br>They are the Igaguri teaching. | I grew up hearing that. It's<br>what the Igaguri school teaches. |
| 169938 | Please fight without<br>fear for your rear. | Go fight! We've got your backs. |
| 169c4c | Using me to hold the line?<br>You two have gotten pretty big. | Using me to hold 'em off? You<br>two sure think you're hot stuff! |
| 16a0a0 | In short, each unit's... Hey!<br>Listen to people until the end! | In other words, each<br>unit's... Hey! Hear me out! |
| 16a54c | Everyone is born with a<br>path that is shown to them. | Everyone has a path laid<br>out for them from birth. |
| 16a980 | Praise, from you, young master?<br>We'll get more than rain tomorrow. | Praise from you, young master?<br>What a storm we'll have tomorrow! |
| 16ac54 | You get to fight yourselves?<br>You two are the best! | You get to fight yourselves?<br>How lucky can you get?! |
| 16ad3c | "Let's all work together<br>for a peaceful world!" | "Let's all work together for<br>the sake of a peaceful world!" |
| 16c04c | Looks like the fate of<br>the world was ours. | Looks like we get to decide<br>the fate of the world. |
| 16c024 | Those without power have<br>no right to complain. | If you're too weak,<br>you don't get a say. |
| 16c8bc | Got the Miracle Locket! | Got the Miracle Pendant! |
| 16c818 | Got the Battle Axe! | Got the Bloody Axe! |
| 16c7f4 | Got the Dhaos Emblem! | Got the Derris Emblem! |
| 16c6ac | Fate... can always be changed.<br>The future must be full of chances... | Fate... can be changed. The future<br>holds endless possibilities... |
| 16d15c | Bwahaha! I am Demon King Jababa!<br>I crossed time to be the strongest! | Ha! I, Demon King Jababa, crossed<br>time and space to be the strongest! |
| 16d26c | Bwahaha! Let me tell<br>you something nice. | Bwahaha! I'll let you<br>in on a little secret. |
| 16dc30 | We'll manage, unless he says,<br>"Let's settle this by arm wrestling!" | We'll be fine unless he says,<br>"Rock, paper, scissors!" |
| 16ddf8 | Wh-What's with that silly grin?!<br>Wait for me, @B! | Wh-What's with that lovestruck<br>grin?! Wait for me, @B! |
| 16e3b8 | Got the<br>Blue Rod! | Got the Blue Crystal Rod! |
| 16f87c | A gift for the sword from heaven!<br>Reid Hershel! | A swordsman with a gift<br>from heaven! Reid Hershel! |
| 170648 | Thank goodness... The scientists<br>can handle the magitech weapons. | Thank goodness... The scientists can<br>stop the runaway magitech weapons. |
| 1aa02c | ...they stripped them off the us<br>of a hundred days from now. | ...they took them off us<br>a hundred days in the future. |
| 1a9ee8 | Let's see... "We're off to the Gate.<br>East or west? It's a se-cret!" | Let's see... "Off to the Rebirth<br>Gate! East or west? Se-cret!" |
| 1a99dc | ...You have to admire it. Just two<br>people, and they outwit us each time. | ...Impressive. Two people outwit<br>a whole army of heroes every time. |
| 1a99a4 | They even use Mimic costumes<br>better than we do... | They're far better at using<br>Mimic costumes than we are... |
| 1a966c | I'm fine. At least nobody killed<br>the us of a hundred days ahead... | I'm fine. It turns out we weren't<br>murdered 100 days from now... |
| 1a9590 | If only we knew what happens in<br>the next hundred days... | If only we knew what happened<br>a hundred days from now... |
| 1a9140 | I thought it'd be more striking<br>to shout something as we change. | I thought a shout before we<br>change might make an impression. |
| 1a8e94 | Heh heh. To think that tomorrow<br>there'll be no more "T-T-Terrible... | Heh. No more of the Professor's<br>"T-T-Terrible news! Terrible!"... |
| 1a8e60 | ...news! Terrible!" It's a little<br>sad, isn't it? Good night. | ...from tomorrow on.<br>I'll miss it a little. Good night! |
| 1a8da8 | "I need to speak with you. Please<br>come to the Remi Ruins. Suzu" | Let's see... "Please come to the Remi<br>Ruins. We need to talk. Suzu" |
| 1a8c28 | They're a hundred days stronger,<br>so tomorrow's going to be tougher. | They're 100 days stronger,<br>so tomorrow's always tougher! |
| 1a8ad8 | There's no need to hurry... Friends<br>you'll never see again are in town. | No rush... Friends you'll never<br>see again are waiting in town. |
| 1a89c8 | Even villains don't always act<br>out of profit and loss. | Even villains don't always<br>ask what's in it for them. |
| 1a8990 | Like justice...? What a pain. I'm<br>going to sleep. Good night. | Like the good guys...? That's<br>tricky. I'm off to bed. Night. |
| 1a895c | The us of a hundred days ahead<br>get killed by those two, right? | Those two kill our future selves<br>a hundred days from now, right? |
| 1a88e4 | But they risked their lives<br>to save the Katz for us... | But they risked their<br>lives to save the Katz... |
| 1af884 | Reid, Farah and Keele, missing<br>since the Encounter Ruins... | Reid, Farah and Keele went missing<br>in the Encounter Ruins accident. |
| 1af5a4 | 1 or 2, it doesn't matter which.<br>Just take back a @D! | The @D I or II, either<br>will do! Get one back at all costs! |
| 1aeb88 | ...to the door at the far end.<br>Then wait for @G. | ...to the door at the far end. Then<br>wait for word from @G. |
| 1ae930 | The other three teams will be<br>sacrificed to get you there. | We'll sacrifice three teams to get<br>you both to the bottom floor. |
| 1b0ed0 | @B, @G...<br>They want only you two at the ruins? | @B, @G...<br>Just you two at the Remi Ruins? |
| 1b0de8 | Your goal is to find the kidnapped<br>Chelsea and the missing Garr. | Rescue Chelsea, who's been<br>kidnapped, and Garr, who's missing. |
| 1bb3b0 | The elder told me to bring you some<br>rare goods from our village, meow. | At the elder's suggestion, I brought<br>rare goods from Katz Village, meow! |
| 1bc518 | Today I'll be a true hero, and the<br>beautiful maiden Ki... Mwheheh... | Today I'll be a true hero! Then,<br>with the fair maiden Ki... Heh heh... |
| 1bc8a0 | Even I don't know that. But from<br>the @D, what I'm sure of... | Even I don't know. All I know is<br>what I saw from the @D... |
| 1bc864 | ...is that I saw the land blown away.<br>Homes, forests... people... all of it. | ...the land blown away. Houses,<br>forests... people... every last one. |
| 1bc804 | They know that the southern half<br>of Minacle turned to rubble. | They only saw the southern<br>half of Minacle turn to rubble. |
| 1bd50c | @B, @G, be well.<br>Live long, for those two's sake, too. | @B, @G, farewell!<br>Live well for those two, too. |
| 1bd248 | Those poor things... Oh, well.<br>Tomorrow's always tougher! | Poor things... Whatever happens,<br>tomorrow's always tougher! |
| 148dac | Meeting Place | Forest Meeting Place |
| 148d54 | Backyard (No. 1) | Backyard (I) |
| 148d44 | Backyard (No. 1 damaged) | Backyard (I damaged) |
| 148d38 | Backyard (No. 2) | Backyard (II) |
| 187eac | ...but in the near future, a bigger,<br>deeper Time Drift is sure to form. | ...but a bigger, more serious<br>Time Drift will form very soon. |
| 188160 | Nine times out of ten, yeah. | Almost certainly. |
| 1883ec | Those fake Farahs and Keeles were<br>way beyond ordinary disguises. | The fake Farah and Keele were<br>way beyond ordinary disguises. |
| 188ff4 | The very keys to the burial<br>chamber are famous treasures... | Even the keys to the room before<br>the tomb are famous treasures... |
| 188f78 | Then they stabbed us in the back...<br>Like biting the dog that feeds you. | Then they betrayed us... Like<br>biting your own dog's hand! |
| 188f4c | Dear, isn't it the hand<br>that feeds you...? | Dear, dogs have paws, not hands... |
| 189454 | "Tomorrow's always tougher"...<br>@G, is that your motto? | "Tomorrow's always tougher"... Do<br>you always say that, @G? |
| 189658 | That's because someone went<br>"Heaps?!" and only saw treasure. | Because someone yelled "Heaps?!"<br>and got distracted by treasure. |
| 1898f4 | Well, I've only seen them<br>around the Katz Village... | Well, I only saw them a few<br>times in Katz Village... |
| 18987c | For that, your teamwork<br>was perfect. | Even so, you worked<br>together perfectly. |
| 189ba4 | It's the order to cut the cords<br>when you stop a bio-copier. | That's the order to cut the<br>wires to stop the bio-copier. |
| 18a548 | I'm ashamed to say it... It never<br>crossed my mind that the Mimics... | I'm ashamed... It never occurred<br>to me that the enemy Mimics... |
| 18ab8c | Every mission from now on is about<br>guarding the items on the tablet. | Guard the items listed on the tablet<br>at all costs, every mission. |
| 18b15c | A Mimic costume shows what a<br>person might become, right? | Mimic costumes show what we<br>might become someday, right? |
| 18b754 | Killing pain in your body's a lot<br>easier than killing it in your heart. | Numbing your body is way easier<br>than numbing the pain in your heart. |
| 18bc68 | We are one and the same. We live in<br>separate worlds and mustn't meet. | We're one and the same. We can<br>only exist in separate timelines. |
| 18bc30 | So the two of us can't stay<br>in the same world for long. | We mustn't meet. We can't<br>stay in the same world for long. |
| 18bb44 | You and the you of a hundred days<br>from now share the fate we do. | You and your future selves,<br>100 days ahead, share our fate. |
| 18c0c4 | So you have to do it "at once," from<br>worlds where time runs differently? | You must act "at the same time" in<br>worlds where time flows differently? |
| 18c508 | The hero in Rebirth, the newest<br>legend, is the exact opposite... | In the latest legend, Rebirth,<br>the idea of a hero is... |
| 18c4d0 | ...of the heroes so far. There seems<br>to be a lot of story behind it. | ...the exact opposite of what we're<br>used to. Sounds complicated. |
| 1711b0 | I bet it's that, Cress! Mmm, her<br>figure? It's her figure, isn't it?! | I knew it, Cress! Is it her chest?<br>It's her chest, isn't it?! |
| 1715d4 | So one hand defends and the other<br>attacks. Is that how it works? | One sword blocks, the other strikes.<br>Is that how you wield two swords? |
| 171d8c | Chester, why do you look<br>at me with such eyes? | Chester, why are you<br>looking at me like that? |
| 1720c0 | Bow practice agaaain? It's hard<br>being a beginner, huh, Chester? | More archery practice? Being<br>an amateur is tough, huh, Chester? |
| 1724e8 | Oh, come on, Mint, don't be so<br>shy. I just want to compare! | Oh, come on! It's just your chest.<br>A little peek won't hurt! |
| 1724c0 | Ooh, Philia, you're next!<br>Come here, come here! | Ooh, Philia! Let me see yours, too!<br>Come on, let me see! |
| 172464 | Aww, I'm so jealous. Why do<br>you two get to be so curvy? | Aww, I'm so jealous! How come<br>you two have such big busts? |
| 172430 | Oh, Rutee and @G,<br>you're fine. You're no help at all. | Oh, I can skip you, Rutee and<br>@G. Nothing to learn there. |
| 1723d8 | Hey, Team Curvy against Team<br>Flat! Now that'd be a fun fight! | Team Busty vs. Team Flat!<br>Now that'd be a fun fight! |
| 172a44 | Huh? The book of legends says<br>Claus is under his wife's thu... | Huh? The legends say Claus<br>is under a woman's thumb... |
| 172a0c | Ha ha ha, my dear @B. A<br>man has his circumstances, you see. | Ha ha ha... @B,<br>my boy, a man's got his reasons. |
| 172dc0 | But they don't fully match your<br>world's. That's worth studying. | Why don't they match those in your<br>world? That's worth looking into. |
| 172d30 | If we study that, it could<br>become a great asset to us. | Studying that could give<br>us a real edge in battle. |
| 17313c | Hm? What, are you asking Arche<br>for advice about your figure? | Huh? Are you asking Arche<br>for advice about your chest? |
| 1730ec | Asking Arche won't<br>make you any curvier! | Asking Arche won't make<br>your breasts any bigger! |
| 173cf0 | It's your own fault for being<br>in such a "curry" to eat it! | Because curry's always<br>been hot stuff! Get it? |
| 174458 | What made you want to tell<br>me why you're a Lens hunter? | Why the sudden urge to tell<br>me why you're a Lens hunter? |
| 174280 | Ohhh, this is so frustrating! Just<br>grab her and kiss her already! | Oh, I can't stand the suspense!<br>Just pounce on her already! |
| 17425c | Or maybe Stahn's the<br>one who'll get grabbed...? | Maybe Stahn's the one<br>who'll get pounced on... |
| 1747f8 | It feels like you've been getting<br>ahead of me all this time. | I get the feeling you keep beating<br>me to wherever I'm headed. |
| 17478c | I'm kind of busy. I overslept,<br>so I have to scrub the floors. | I'm busy! I have to scrub<br>the floor for sleeping in. |
| 1759c8 | Everything you say is annoying.<br>Oh, well. Can I see Chaltier? | You're so annoying. Let me<br>see Chaltier there on your belt. |
| 175918 | Hmm, hmm... About 1.32 times<br>harder and stronger than before. | Hmm... Hardness and attack<br>power are up by a factor of 1.32. |
| 175c14 | Dehyahyahya! However I laugh,<br>it still beats you, I'd say. | Dehyahyahya! At least I laugh.<br>That's more than I can say for you! |
| 176bf0 | Hmph, as soft as ever. What<br>good is it to pity an enemy? | Hmph, as soft as ever. Why<br>grow attached to your enemies? |
| 176e6c | I once got to see her from<br>far, far away, and that's her! | That's Philia! I used to be lucky<br>to get a glimpse of her from afar! |
| 176e34 | Ahh, that refined speech, that<br>grace, and those clever glasses! | Ah, that refined voice, that<br>grace, those scholarly glasses! |
| 176d90 | Hey, no fair, @G! Give<br>'em to me! Please give 'em to me! | Hey, no fair, @G!<br>Gimme a pair, too! I mean, please! |
| 1773fc | Not a fight. More like a<br>friendly street match. | A fight? No, more like<br>an impromptu duel. |
| 177d14 | You have to go after a<br>man much more actively! | When you like a guy, you<br>have to be more forward! |
| 179058 | Ohhh! My soul brothers! Let's<br>keep that thing going till tomorrow! | Ohhh, my soul brothers! Let's do<br>that thing till tomorrow's... thing! |
| 1793c4 | Dammit, there's gotta be a way<br>to make that Stahn squeal... | Dammit, how can I take that<br>bastard Stahn down a peg? |
| 179608 | Hey, you two! I'll give you<br>this, so root for my love! | Hey, you two! Take this<br>and help me win her over! |
| 17a44c | And mine is merely green<br>peppers and carrots. | And in my case, it's simply<br>green peppers and carrots. |
| 17a410 | Make it sound as cool as you<br>like, you're still just picky eaters! | Dress it up all you want. You're<br>still leaving food on your plates! |
| 17b188 | ...So they're close after all.<br>What is this, bragging...? | ...So they're close after all. Are<br>they showing off their love life? |
| 17b588 | Heh heh, thanks! It's<br>called Rasheans dye... | Heh heh, thanks! This is what<br>we call Rasheans Cloth... |
| 17ba5c | You're as weak as ever. You've<br>only got half as much as me! | No stamina, as usual. You're only<br>carrying half as much as I am! |
| 17bd24 | Got the Reonoa Lexicon! | Got the Leonoa Encyclopedia! |
| 17ce78 | It's the badge of Sylesia, the<br>free army you lead, right? | That's the Shileska Freedom Army<br>badge! You're the leader, right? |
| 17cd98 | Awesome! So cool! The<br>miacis in our hearts! | Awesome! So cool!<br>Miacis to our hearts! |
| 17cd84 | The miacis in our hearts! | Miacis to our hearts! |
| 17d11c | Isn't there a saying that no<br>one animals like can be bad? | They say if animals like you, you<br>must be a good person. Right? |
| 17d7bc | A noble thief who punished wicked<br>merchants and soldiers for the poor. | He punished crooked traders<br>and soldiers and gave to the poor. |
| 17da60 | Ah, that must be the<br>Doenis flower in my hat. | Ah, that must be the<br>Donies flower in my hat. |
| 17df0c | Got Correine's Pot! | Got Colain's Pot! |
| 17e7a4 | Besides, fighting yourselves?<br>You two are the best! | Besides, you get to fight<br>yourselves! How great is that?! |
| 17ef54 | I'm not gonna talk to any rough<br>girls like a certain someone! | I'd never hit on a crude<br>woman like a certain someone! |
| 17eee8 | Shtop it! Pleash, I'm shorryyy... | Shtop! Forgive me!<br>I won't shay it again... |
| 179e7c | Hey, @B, @G.<br>Here for one of my greatest hits? | Hey, @B, @G.<br>Want to hear a Karyl number? |
| 17bad8 | You only said we'd go to the forest.<br>If I'd known it was for wood... | You said we were off to the woods.<br>Had I known it was for firewood... |
| 17f420 | First up, sweet Mint!<br>What a nice, slim figure! | First up, sweet Mint!<br>What a lovely, slim waist! |
| 17fa74 | Heh... So trusting people<br>too easily runs in the family. | Heh... You get that trusting<br>nature from him, too. |
| 180540 | But if you lose a friend or family,<br>they may never come back. | Lose a friend, a sibling, anyone you<br>love, and they may never come back. |
| 180fc4 | No matter how much you study at<br>school... Uh-oh! It's the Professor! | No matter how hard you study...<br>Uh-oh! Professor Raine! |
| 1812dc | Just like up till now, from<br>now on, forever and ever... | I hope we can go on like<br>this forever and ever... |
| 1812a4 | ...I'd like to keep walking<br>by your side, Lloyd. | ...walking side by side, Lloyd. |
| 181638 | My Exsphere and Noishe may hold<br>the secret of my birth. | Noishe and the Exsphere on<br>my hand may be clues to my birth. |
| 181880 | Yeah! Dwarven Vow number eleven!<br>"Lying is the first step to thievery!" | Dwarven Vow #11! "Lying is the first<br>step on the path to thievery!" |
| 18211c | Do they get along badly with<br>elves and humans there, too? | Do they clash with elves and<br>humans in your world, too? |
| 18240c | I think Genis's cup-and-ball<br>isn't bad at all. | I think Genis's kendama<br>is pretty neat. |
| 182ad8 | "Lying is the first step to thievery!"<br>Um... What were the others? | "Lying is the first step on the path<br>to thievery!" Um... What else? |
| 183774 | Corrine's a man-made Summon<br>Spirit from a lab, and my best friend! | Corrine's my best friend,<br>an artificial spirit from the spirit lab. |
| 183628 | By the way, Sheena, what's<br>a man-made Summon Spirit? | By the way, Sheena,<br>what's an artificial spirit? |
| 183610 | It's a Summon Spirit that's<br>man-made, of course! | It's a spirit made artificially! |
| 1839dc | ...the daughter of me<br>and Sheena, maybe! | ...the daughter of yours<br>truly and Sheena! |
| 1839b0 | Sheena, how about dinner<br>tonight? Dehyahyahyahya! | So, Sheena, how about<br>tonight? Dehyahyahyahya! |
| 183c50 | Sweet, innocent Mint! And<br>the one-of-a-kind Meredy! | Sweet, innocent Mint! And Meredy,<br>for those with more unusual tastes! |
| 183f04 | They pick your bride at birth, and<br>your food's tasted till it's cold. | They pick your bride at birth.<br>Poison checks leave your food cold. |
| 183ec8 | You're treated like some rare<br>beast and torn from your parents... | You're a rare beast to them,<br>taken from your parents as a child... |
| 1847b0 | Hrrrngggh... Gggghhh...<br>Dammit! I'll remember this! | Hrrrngggh... Gggghhh...<br>Dammit! You'll pay for this! |
| 1849e0 | It might atone for a little... Very<br>well. I want you to hear it, too. | It's the least I can do to atone.<br>Yes, I'd like you to hear it. |
| 18246c | No, no, a cup-and-ball for a<br>weapon is odd, if you ask me... | Still, a kendama's an odd choice<br>of weapon, don't you think? |
| 18ec10 | I'm truly ashamed. If the enemy<br>has Mimics of their own...%k<br>...I should have foreseen a<br>false @B or @G. | I'm ashamed. With<br>enemy Mimics around...%k<br>...I should've expected fake versions<br>of @B and @G. |
| 19098c | If we beat the enemy Mimics, I think<br>we can save the future you, too...%k<br>Anyway, let's just do our<br>best at what we can do now! | Beat the enemy Mimics and we may<br>save you two 100 days from now...%k<br>For now, let's give it all we've got! |
| 191d40 | Dymlos, Atwight, and Judas...%k<br>Never let their sacrifice<br>be in vain. Understood? | Dymlos, Atwight, and Judas...%k<br>Don't let their hopes go<br>to waste. Understood? |
| 19458c | They say the pair in the Remi Ruins<br>is far stronger than any monster.%k<br>Be ready for a hard fight, you two. | That man and woman in Remi Ruins<br>are far stronger than any monster.%k<br>Be ready for a hard fight, you two. |
| 195d38 | I couldn't forget the Sakura<br>Diner. I just came for a bite. | I couldn't forget the food at Sakura<br>Diner. Just came for a bite. |
| 196994 | ...If those two are @B<br>and @G, then...%k<br>...someday you'll make the<br>world... Oh, sorry! Forget it! | ...If those two are @B<br>and @G...%k<br>...then someday you'll do that<br>to the world... Oh! Sorry, never mind! |
| 19af94 | If you don't get something about<br>costumes, ask those two...%k<br>...at the Costume Shop. Leave<br>clothes to the clothes experts! | Got costume questions? Ask<br>those two at the Costume Shop.%k<br>Mochi from a mochi maker,<br>clothes from a tailor, as they say! |
| 19adcc | So the Time Drift is a dump for<br>warps and contradictions in time...%k<br>No point in staying long<br>in a place like that. Brrr! | The Time Drift's a dump for warps<br>in spacetime and paradoxes, huh?%k<br>Let's not stick around there. Brrr! |
| 19c010 | Dymlos, Atwight, and Leon...%k<br>Never let their sacrifice<br>be in vain. Understood? | Dymlos, Atwight, and Leon...%k<br>Don't let their hopes go<br>to waste. Understood? |
| 19d0c0 | That they're the same people as<br>you is all well and good, but...%k<br>...the question is why the future you<br>wants to revive the demon king. | So those two are you. Fine. But...%k<br>...why would your future selves<br>want to revive the demon king? |
| 19e440 | I have no idea what those<br>two enemies are after, but...%k<br>...I can see how serious their eyes<br>are. Every bit as much as yours. | I don't know what those<br>two are after, but...%k<br>...I can see it in their eyes.<br>They're just as serious as you are. |
| 19fa74 | It seems someone opened another<br>door leading down in the Remi Ruins.%k<br>If you're going to the ruins,<br>you simply must take me along! | Someone reopened the door<br>leading down into the Remi Ruins.%k<br>If you're going to the ruins,<br>you simply must take me along! |
| 1a2df8 | A taste of home shouldn't be<br>recalled, just never quite forgotten. | Mom's cooking? Best when you<br>don't dwell on it, but never forget it. |
| 1a48f8 | Pony's life story is a real tearjerker...<br>It's never the same twice! | Pony's sad past gets me every<br>time... A new story every day! |
| 1a5b18 | So as not to panic once a<br>battle starts, check the artes...%k<br>...your team leaders have<br>set before you head out. | Don't wait till battle starts<br>to find out you're not ready.%k<br>Check your team leaders' arte<br>settings before you head out. |
| 1900cc | Suzu<br>Elven Forest, Katz Village... | Suzu / Elven Forest,<br>Katz Village, Regent's Manor |
| 18ffb0 | Suzu<br>Sky Fortress | Suzu Fujibayashi<br>Sky Fortress |
| 18ff98 | Suzu<br>Ending | Suzu Fujibayashi<br>Ending |
| 193150 | Garr<br>Elven Forest, Katz Village... | Garr / Elven Forest,<br>Katz Village, Regent's Manor |
| 1930c0 | Garr<br>Flame Maze, Ice Cavern, Coliseum | Garr / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 193a88 | Chelsea<br>Elven Forest, Katz Village... | Chelsea / Elven Forest,<br>Katz Village, Regent's Manor |
| 1939f8 | Chelsea<br>Flame Maze, Ice Cavern, Coliseum | Chelsea / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 194e28 | Bruiser<br>Elven Forest, Katz Village... | Bruiser / Elven Forest,<br>Katz Village, Regent's Manor |
| 194d98 | Bruiser<br>Flame Maze, Ice Cavern, Coliseum | Bruiser / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 195690 | Karyl<br>Elven Forest, Katz Village... | Karyl / Elven Forest,<br>Katz Village, Regent's Manor |
| 19560c | Karyl<br>Flame Maze, Ice Cavern, Coliseum | Karyl / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 198ec0 | Chat<br>Elven Forest, Katz Village... | Chat / Elven Forest,<br>Katz Village, Regent's Manor |
| 198e3c | Chat<br>Flame Maze, Ice Cavern, Coliseum | Chat / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 19970c | Ras<br>Elven Forest, Katz Village... | Ras / Elven Forest,<br>Katz Village, Regent's Manor |
| 199690 | Ras<br>Flame Maze, Ice Cavern, Coliseum | Ras / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 19e590 | Genis<br>Elven Forest, Katz Village... | Genis / Elven Forest,<br>Katz Village, Regent's Manor |
| 1a0428 | Sheena<br>Elven Forest, Katz Village... | Sheena / Elven Forest,<br>Katz Village, Regent's Manor |
| 1a0cc4 | Zelos<br>Elven Forest, Katz Village... | Zelos / Elven Forest,<br>Katz Village, Regent's Manor |
| 1a14b8 | Presea<br>Elven Forest, Katz Village... | Presea / Elven Forest,<br>Katz Village, Regent's Manor |
| 1a1434 | Presea<br>Flame Maze, Ice Cavern, Coliseum | Presea / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 1a1cf8 | Regal<br>Elven Forest, Katz Village... | Regal / Elven Forest,<br>Katz Village, Regent's Manor |
| 1a1c74 | Regal<br>Flame Maze, Ice Cavern, Coliseum | Regal / Flame Maze or<br>Ice Cavern -&gt; Coliseum |
| 1a2584 | Kratos<br>Elven Forest, Katz Village... | Kratos / Elven Forest,<br>Katz Village, Regent's Manor |
| 1782f8 | A master archer's granddaughter,<br>all right. You teach like a pro! | You teach like a pro, Chelsea!<br>A master archer's granddaughter! |
| 191b94 | One person existing twice in a world<br>warps spacetime. It's dangerous.%k<br>Keep that in the back of your<br>mind. It may prove useful. | Two selves in one world speed up<br>spacetime distortion. It's risky.%k<br>Keep that in mind.<br>It may prove useful. |
| 194470 | First the petrifying ray, now<br>costumes... It gives me a headache. | First the petrifying ray, now<br>costumes... I dread what's next. |
| 194430 | They stole both the @Ds...<br>So the enemy means business now. | They stole both @D<br>ships... They're serious now. |
| 18f7b4 | So they've got costumes, too,<br>huh? How'd they get them?%k<br>Maybe the you from a hundred days<br>on got careless and was robbed? | They've got costumes, too?<br>How did they get them?%k<br>Did you two slip up 100 days<br>from now and get yours stolen? |
| 19da34 | Weird... Professor Raine's group is<br>with @B, @G...%k<br>...on board the @D...<br>Huh? That @D's color... | Odd... I'm sure Raine and the others,<br>@B and @G...%k<br>...got on the @D...<br>Huh? That @D's color... |
| 1a2d04 | Tears for salt, blood for sweet...<br>Cooking's a war with fate. | Salt like tears, sweet as blood...<br>Cooking's a battle with karma. |

</details>

## v1.2

Changed the default hero name to Julio.

## v1.1

Revised the script and menus after a full review.

## v1.0

Initial English patch.
