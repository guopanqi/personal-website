Trawling in the deep: How Black Salt Games made spooky fishing RPG, *Dredge*  
深入拖网：黑盐游戏工作室如何打造恐怖钓鱼 RPG《Dredge》

How do you create waves that don't scupper players, and what goes into building an accessible fishing mini-game? Here there be answers.  
如何制造不会把玩家掀翻的海浪？一个易于上手的钓鱼小游戏又是如何打造出来的？答案就在这里。

Chris Kerr, Contributor  
克里斯·克尔，撰稿人

April 27, 2023  
2023 年 4 月 27 日

This interview has been edited for clarity and contains mild spoilers for *Dredge* 
本访谈经过编辑以求清晰易读，并含有少量《Dredge》剧透

![A screenshot from Dredge showing a fishing trawler sailing past a lighthouse at sunset](assets/Dredge-黑盐游戏工作室的恐怖钓鱼RPG开发复盘/dredge-header.png)

*Dredge* is a sometimes spooky, sometimes chill adventure game about taming the seas, catching fish, and unravelling an eldritch mystery. It also happens to be one of the most engrossing titles I've had the fortune of playing this year, largely because it has that rarest of things: an impeccable vibe.  
《Dredge》是一款时而诡异、时而惬意的冒险游戏，主题是征服大海、捕捞鱼获，并揭开一桩古老神秘的谜团。它恰好也是我今年有幸玩到的最令人沉醉的作品之一，很大程度上是因为它拥有那种最为稀缺的品质：无懈可击的氛围。

Despite being on shelves for less than a month, New Zealand-based developer Black Salt Games says *Dredge* has already surpassed its wildest expectations. So, in a bid to understand just how the studio summoned its barnacle-clad success story from the briny depths of game development, we caught up with Joel Mason (programmer/writer), Alex Ritchie (lead artist), and Mikey Bastiaens (3D artist/animator) for a postmortem set on the high seas.  
尽管上市还不到一个月，新西兰开发商黑盐游戏工作室（Black Salt Games）表示《Dredge》已经超出了他们最大胆的预期。为了弄清这家工作室究竟是如何从游戏开发的咸涩深海中召唤出这个藤壶附身的成功之作，我们采访了乔尔·梅森（程序员/编剧）、亚历克斯·里奇（首席美术）和米基·巴斯蒂恩斯（3D 美术/动画师），带来这场发生在公海之上的复盘访谈。

As you'd expect for a game in which you spend the vast majority of your time carving through open ocean, one of the biggest challenges when developing *Dredge* was finessing how the water itself should behave. "Wave simulation is not a trivial matter. There were a number of bugs that we eventually ironed out, but there was a period of probably at least six months where we'd be tweaking the water every week," says Mason.  
正如人们所料，在一款绝大部分时间都用来劈波斩浪的游戏中，《Dredge》开发的最大挑战之一，就是打磨水体本身应有的表现。“波浪模拟不是一件简单的事。我们最终修复了不少 bug，但大概有至少六个月的时间，我们每周都在调整水体，”梅森说道。

"We decided early on that we didn't want the water physics to move the boat, because the location of the player in the world should result from the choice players make in relation to their time resource. So we didn't want you to just be able to sort of float everywhere for free in a way."  
“我们很早就决定，不希望水体物理去推动船只，因为玩家在世界中的位置应当来自他们围绕时间资源所做的选择。所以我们不希望你能某种程度上免费地四处漂来漂去。”

## Where the water tastes like brine  
## 咸涩之水

Ritchie reveals there was one version of the game where the waves would slowly move a player's boat, pulling them out to sea like a piece of driftwood. The studio quickly nipped that behavior in the bud, because movement in *Dredge* directly correlates to the game's time resource (pushing its day/night cycle forward) and the team didn't want to leave in a workaround–even if it was rather unpredictable.  
里奇透露，游戏曾有一个版本：海浪会缓缓推动玩家的船只，像一块浮木一样把人拖向外海。工作室迅速把这种行为掐灭在萌芽状态，因为在《Dredge》中移动直接对应游戏的时间资源（推动昼夜更替），团队不希望留下这种变通方案——即便它其实相当不可预测。

It was also difficult to decide how waves in *Dredge* should work. The team wanted to have a weather system that changes over time, allowing the calm seas to quickly turn into choppy waters when a storm rolls in. It's another design choice that helps ward off complacency and ensure players remain a little on edge, even after they've found their sea legs. Still, filling the world with a tempestuous ocean that didn't turn players' rattling tugboats into high-powered cruise missiles required some fine tuning.  
决定海浪该如何运作同样困难。团队想要一个随时间变化的天气系统，让平静的海面在风暴来临时迅速变成波涛汹涌的水域。这是另一项帮助玩家保持警觉、避免自满的设计选择，即便他们已经适应了航海。尽管如此，要让整个世界充满狂暴的海洋，又不至于把玩家那艘哐当作响的拖船变成超音速巡航导弹，还需要一些精细调校。

![An example of dynamic wave height in Dredge](assets/Dredge-黑盐游戏工作室的恐怖钓鱼RPG开发复盘/dynamic-wave-height.gif)

《Dredge》中动态浪高的一个示例

"The combination of particularly steep waves and a boat that has a decent number of upgraded engines can result in a ramp," says Mason. "So there was a time where, if you were going fast enough, you could actually fly. You would get enough lift, and then of course you'd land again and sink down to the bottom of the ocean and bounce around.  
“特别陡峭的海浪，加上一艘升级了相当多引擎的船，两者结合就可能形成一个跳台，”梅森说，“所以有一段时间，只要你速度够快，真的能飞起来。你会获得足够的升力，然后当然又会落下去，沉到海底弹来弹去。”

"\[To counter that\] we employed some physics manipulation and also balanced things by asking questions like 'what is the maximum speed we ever want players to go?' That also affects the position of the islands in our world and how far apart points-of-interest needed to be, so it was really important to get that right."  
“［为此］我们运用了一些物理操控手段，并通过提出诸如‘我们希望玩家达到的最高速度是多少？’这样的问题来平衡各方面。这也影响了我们世界中岛屿的位置，以及各个兴趣点之间需要相隔多远，所以把这一点定准非常重要。”

Ritchie explains the team also played around with the shape of waves to prevent players from catching air, smoothing down inclines and doing whatever they could to make them less appealing to Tony Hawk wannabes. "We ended up just going with simple sine wave shapes, and visually that was only slightly different anyway. Technically, you could say they look less realistic, but our game isn't realistic, and the gameplay was much better for the change," they add.  
里奇解释说，团队还调整了海浪的形状，以防止玩家“腾空而起”，磨平坡度，想尽办法让海浪对想当托尼·霍克（职业滑板明星）的人失去吸引力。“我们最终采用了简单的正弦波形状，而且在视觉上本来也就只有细微差别。严格来说，你可以说它们看起来不那么真实了，但我们的游戏本就不追求真实，而且改动之后玩法好了很多，”他们补充道。

"Then we also tweaked movement. For instance, we had to figure out how much damping to put on the speed of the boat to make it so that when players encounter bigger waves, they're slowed down even more. \[...\] We also have a whole system for painting the wave height in the world, so whenever you're near an island we have a texture that controls the maximum possible wave height. It's always set to zero at the edge of islands so that waves can't lift the boat up and beach players. I should add that we're using Unity's built-in physics, which makes it very easy to get going, but then we also have to wrangle with that system, which wants to be very realistic and physically accurate, to create something more controlled."  
“然后我们也调整了移动手感。比如，我们必须弄清楚要给船速加多少阻尼，好让玩家遇到更大的浪时减速得更明显。［……］我们还有一整套在世界中绘制浪高的系统，所以只要你靠近岛屿，就有一张贴图控制着可能出现的最大浪高。在岛屿边缘它始终被设为零，这样海浪就不会把船掀起来、让玩家搁浅。补充一点：我们用的是 Unity 内置的物理系统，它上手非常容易，但随后我们也得和这套系统较劲——它总想表现得非常真实、符合物理规律——才能创造出更可控的效果。”

## The four corners of the earth  
## 世界的四角

When it came to locking in the various mechanics and environments of *Dredge*, the team relied heavily on repeated playtesting to help ensure the difficulty curve didn't become overwhelming. Mason explains that Black Salt never set out to make a difficult game, so the zones and especially the mechanics weren't locked in from the start.  
在敲定《Dredge》的各种机制与环境时，团队大量依赖反复的试玩测试，以确保难度曲线不会变得令人窒息。梅森解释说，黑盐从来没有打算做一款高难度游戏，所以各个区域、尤其是各种机制，并不是从一开始就锁定的。

For example, he says the team spent a while in front of a whiteboard fleshing out the four corners of the map–where *Dredge*'s four main zones are located–before dropping in other points of interest such as towns, people, quest givers, potential quest routes, and other hidden trinkets. "We would place all of those things down, and then we'd have to factor in the monster for the region and how they'd interact with both the environment itself and the player," adds Mason. "We always wanted our monsters to be pretty unique in each zone, and so we did that for Gail Cliffs and Stellar Basin–and that went great–and then we got to Twisted Strand."  
比如他说，团队曾在白板前花了不少时间，勾勒地图的四个角落——《Dredge》的四大主要区域就坐落于此——然后再放入其他兴趣点，比如城镇、人物、任务发布者、可能的任务路线，以及其他隐藏的小玩意。“我们会把所有这些东西放进去，然后还得把该区域的怪物考虑进来，以及它会如何与环境和玩家互动，”梅森补充道，“我们一直希望每个区域的怪物都相当独特，于是我们在盖尔悬崖（Gail Cliffs）和恒星盆地（Stellar Basin）都这样做了——效果很好——然后我们来到了扭曲浅滩（Twisted Strand）。”

![An early mockup of Twisted Strand in Dredge](assets/Dredge-黑盐游戏工作室的恐怖钓鱼RPG开发复盘/twisted-strand.png)

《Dredge》中扭曲浅滩的早期模型

Mason says the team had pencilled in a monster idea for Twisted Strand that initially took the guise of a creature that would charge down players. To counter the charge, players would need to pull out a harpoon gun and shoot it one or more times. "Maybe you'd chase it, maybe it'd chase you, but it was planned to be dynamic," he notes.  
梅森说，团队曾为扭曲浅滩草拟过一个怪物构想，最初它是一种会冲向玩家的生物。为了抵挡冲锋，玩家需要掏出鱼叉枪朝它射上一两发。“也许你会追它，也许它会追你，反正计划是做成动态的，”他回忆道。

There was a problem with that idea, though. The harpoon gun would've relied on first-person aiming, and it became clear those controls wouldn't be easy to use or implement–especially on rough seas. "We thought about doing some auto-aim thing where you just had to be close \[to the monster\] to use the harpoon, or maybe even attach it to the broadside of the boat so that it could auto-fire," continues Mason.  
不过这个构想有个问题。鱼叉枪会依赖第一人称瞄准，而事实证明那套控制既不容易用、也不容易实现——尤其是在波涛汹涌的海面上。“我们考虑过做某种自动瞄准，你只要靠近［怪物］就能使用鱼叉；或者干脆把它装到船的侧舷，让它自动开火，”梅森继续说。

None of those options, however, felt truly satisfying or in keeping tonally. "There were other issues around the harpoon," chirps Bastiaens, "because now players have access to a gun, so what are they going to harpoon? There's obviously a whale that shows up in the game, so they're going to run around and start trying to shoot the whale. Or they'll go to another location and start trying to shoot the town. They'll just shoot things that they're not supposed to, and it'll break the immersion of the game–especially when the world doesn't react back."  
然而这些方案没有一个让人觉得真正满意、或在调性上合拍。“鱼叉还有别的问题，”巴斯蒂恩斯插嘴道，“因为现在玩家有枪了，那他们还能叉什么？游戏里显然会出现一条鲸鱼，所以他们会到处跑着去射那条鲸鱼。或者跑到别的地方去射城镇。他们就是会去射那些不该射的东西，这会破坏游戏的沉浸感——尤其是当世界毫无反应的时候。”

Ultimately, the team felt that *Dredge*, in terms of its actual moment-to-moment gameplay, is more of a puzzle game than anything else, and so forcing players to quickly switch genres by turning the game into an FPS–albeit briefly–would've felt like pulling the rug out from under them.  
归根结底，团队觉得《Dredge》就其逐分钟的实际玩法而言，更像一款解谜游戏；所以强迫玩家突然切换类型、把游戏变成 FPS——哪怕只是短短一瞬——会让人有种脚下毯子被抽走的感觉。

It was a failure that influenced the team's wider design philosophies when it came to implementing *Dredge*'s core mechanics and power-ups. "We wanted to make sure that our abilities, those things you can unlock in every zone, weren't just one trick ponies," Mason adds. "We wanted them to be useful in every zone."  
这次失败影响了团队在实现《Dredge》核心机制与强化能力时更宏观的设计哲学。“我们要确保我们的能力——那些你在每个区域都能解锁的东西——不只是三脚猫功夫，”梅森补充说，“我们希望它们在每个区域都派得上用场。”

That's why, for example, the dynamite players eventually unlock can be used across the entire map to unblock routes, shortcuts, and secret areas that might've previously been inaccessible. It also encourages players to revisit zones after they've completed their respective quest lines to see what they missed last time around. That, in turn, feeds into the title's underlying time management mechanic, as each of those longer journeys to the larger zones will consume more daylight, increasing the risk of players being caught out at night and encountering all manner of unsavory creatures that could bring about wreck and ruin.  
这就是为什么，比如玩家最终解锁的炸药，可以在整张地图上使用，打通那些此前可能无法进入的路线、捷径和秘密区域。它也鼓励玩家在完成各自的支线任务后重访各个区域，看看上次错过了什么。而这又反过来呼应了游戏底层的时间管理机制：前往更大区域的每一段漫长旅程都会消耗更多白昼，增加玩家在夜间被困、遭遇各种可能带来毁灭的险恶生物的风险。

## The nightman cometh  
## 夜行人将至

Those moments of horror and tension that arise from players being forced to confront the moonlit abyss are the main reason Black Salt chose to lean into time as a resource. The team explains an early prototype actually asked players to focus on fuel management, but it was challenging to make that specific loop feel like anything other than tedious busywork.  
玩家被迫直面月光下深渊时产生的那些恐怖与紧张时刻，正是黑盐选择把“时间”作为核心资源的主要原因。团队透露，早期原型其实让玩家专注于燃料管理，但很难让那个特定循环感觉不像乏味的琐事。

"We added fuel to the prototype," says Mason, "and there were a few different thoughts behind it. One was that players should have to push a refuel button every time they visit a dock, but when they did that it felt like a nothing transaction because fuel was really cheap. But, if you forgot to push it, that sucked.  
“我们在原型里加入了燃料，”梅森说，“背后有几种不同的考虑。其一是玩家每次靠岸都得按一次加油按钮，但真按了又觉得这操作毫无意义，因为燃料实在太便宜。可要是忘了按，那感觉糟透了。”

"Alternatively, we could've made the refueling automatic, but that made the mechanic feel irrelevant until the point where you actually run out of fuel on the water. And we said 'well, we're not going to kill the player for that, so let's just make them move really slowly.' That also didn't feel good, but we still wanted players to feel the excitement of being caught out at night, so that's why time became the resource instead."  
“另一种做法是让加油自动化，但那会让这个机制显得无关紧要，直到你真的在海上把燃料用光为止。于是我们说‘好吧，我们不会因此杀掉玩家，那就让他们开得极慢好了’。那感觉也不好，但我们仍然希望玩家体会到夜间被困的刺激——所以时间才成了资源。”

![A screenshot of Dredge showing the player approaching a glowing relic at night](assets/Dredge-黑盐游戏工作室的恐怖钓鱼RPG开发复盘/spooky-relic.jpg)

Discussing those early prototypes, Ritchie says the core gameplay loop that has always been the backbone of *Dredge* is: Go Out \> Get Fish \> Sell \> Upgrade \> Go Out \> Get Caught At Night. That said, in the original prototype none of the fishing mini games that prop up the mechanism actually existed. Players simply held a button down and the fish were reeled in, then they'd need to figure out how to fit it into their [spatial inventory](https://www.gamedeveloper.com/design/deep-dive-the-surprising-depth-of-spatial-inventories-in-dredge)–which, itself, was added to replace a simple inventory list that didn't really contribute to gameplay.  
谈到那些早期原型，里奇说，《Dredge》一直以来作为支柱的核心玩法循环是：出海 > 捕鱼 > 卖鱼 > 升级 > 出海 > 夜里被抓。话虽如此，在最初的原型中，支撑这一机制的钓鱼小游戏其实一个都不存在。玩家只需按住一个按钮，鱼就被收了上来，然后他们得想办法把鱼塞进[空间物品栏](https://www.gamedeveloper.com/design/deep-dive-the-surprising-depth-of-spatial-inventories-in-dredge)——这个物品栏本身，就是为了取代一个对玩法毫无贡献的简单清单式背包而加入的。

Although the studio eventually decided to accentuate that aspect of gameplay with a myriad of fishing games, most of which revolve around timed button presses, they never wanted those to feel make-or-break. "One of our core design pillars was that fishing should not be frustrating. It also needed to be reasonably accessible as well," says Mason.  
尽管工作室最终决定用五花八门的钓鱼游戏来强化这一玩法侧面（其中大多围绕限时按键展开），他们从不希望这些环节成为成败关头。“我们的核心设计支柱之一，是钓鱼不应该让人挫败。它同时也需要相当易于上手，”梅森说。

"I'm a huge fan of Stardew Valley and everything about that game–except, perhaps, the fishing. It's just too finicky and frustrating, and it removes me from the experience. That's why, one of our core pillars, was that the fishing mini-games in *Dredge* must be optional. As you start the mini-games, you're already catching the fish whether you're pushing any buttons or not. It's just happening, and you can either help it along or potentially hinder it if you mess up that skill check, but if you do nothing it'll still complete itself.  
“我是《星露谷物语》的超级粉丝，喜欢那款游戏的一切——除了钓鱼。它太琐碎、太让人挫败了，会把我从体验中拽出来。这就是为什么，我们的核心支柱之一是：《Dredge》里的钓鱼小游戏必须是可选的。小游戏一开始，无论你按不按按钮，鱼其实已经在被捕了。它就是会发生，你可以助它一臂之力，也可能因为搞砸了技巧判定而帮倒忙；但即使你什么都不做，它也会自己完成。”

"It adds a bit of risk-reward while keeping fishing fairly accessible. We also have an accessibility setting that removes some penalties from the mini-games to make it easier, because *Dredge* isn't a fishing sim."  
“它在保持钓鱼相当易上手的同时，也增添了一点风险与回报。我们还有一个无障碍设置，可以去掉小游戏中的某些惩罚、让难度更低，因为《Dredge》不是钓鱼模拟器。”

## You know what's really creepy? Scope  
## 你知道什么才是真正令人毛骨悚然的吗？范围

When we ask the team to chat about their successes, the twisted form of scope creep emerges from the shallows. Black Salt, though, managed to ward off that particular menace by adhering to its original vision of how large the game should be. Although there was mechanical iteration resulting in features either being saved or tossed overboard, *Dredge*'s final form is remarkably similar to the studio's earliest pitch.  
当我们请团队聊聊他们的成功之处时，以扭曲形态出现的“范围蔓延”从浅滩中浮了出来。不过黑盐通过坚守最初对游戏规模的设想，挡住了这一特定威胁。尽管在机制迭代中不断有功能被保留或被扔下船，《Dredge》的最终形态与工作室最早的提案惊人地相似。

Bastiaens explains there wasn't really a time when the team had to crunch, and all of the features they deemed necessary were properly scoped out so they knew how long it would take to implement each one. "We knew that for one thing to happen, we might have to pull something away in another areas," they say, "so we knew how to stay on track."  
巴斯蒂恩斯解释说，团队几乎从来没有不得不赶工（crunch）的时候，他们认为必要的所有功能都经过了合理范围评估，因此知道实现每一项需要多长时间。“我们知道，为了让某件事发生，可能就得在别的地方撤掉一些东西，”他说，“所以我们知道如何保持在正轨上。”

For Mason, scope management essentially boils down to asking some simple but critical questions: How long is this going to take? And is this feature actually worth the time investment–will it actually improve the product?  
对梅森来说，范围管理本质上归结为几个简单却关键的问题：这要花多长时间？这个功能真的值得投入这些时间吗——它真的会提升成品吗？

Ritchie, meanwhile, notes the art style the team chose for *Dredge* also helped ensure development never became too chaotic. Although he feels the painterly look is appropriate for the game, he notes that it's also a "production friendly" aesthetic that allowed the team to stay on track. "If we had chosen to do something with more detail or fully 3D characters, it would have taken a lot more time. But I'm still really happy with how it looks, and when you consider how much time it actually takes to make an asset versus how good it looks in the final product, I think it worked out well."  
里奇则指出，团队为《Dredge》选择的美术风格也有助于确保开发不会变得过于混乱。尽管他认为绘画感的美术风格与游戏很搭，但他也指出，这是一种“对生产友好”的美学，让团队得以保持进度。“如果我们选择做细节更多或完全 3D 的角色，会花多得多的时间。但我依然对它现在的样子非常满意；当你考虑到制作一个资产实际花的时间、和它在成品中的观感相比，我认为结果很好。”

*Dredge* is out now on Steam, Nintendo Switch, PlayStation 4, PlayStation 5, Xbox One, and Xbox Series X | S.  
《Dredge》现已登陆 Steam、Nintendo Switch、PlayStation 4、PlayStation 5、Xbox One 和 Xbox Series X｜S。

---

原文：[Trawling in the deep: How Black Salt Games made spooky fishing RPG, Dredge](https://www.gamedeveloper.com/design/trawling-in-the-deep-how-black-salt-games-made-spooky-fishing-rpg-i-dredge-i-)（Game Developer，Chris Kerr，2023-04-27）
