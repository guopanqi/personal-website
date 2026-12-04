# Your Ambition Is Your Agent's Bottleneck

**Addy Osmani** · [原文链接 / Original article](https://x.com/addyosmani/article/2128026328871952420)

## Your Ambition Is Your Agent's Bottleneck

The 10--100x more ambitious version of your goals may be more achievable with today's models than you think. You may be holding yourself back. That's because you need to overcome not just your own but also the model's estimate of its capabilities. If you do, you will rarely be blocked by its ability to do the work; you'll be blocked by the need to verify it, make decisions about it, or kill it. So the essay is mostly about these.

今天的模型，可能已经能够让你实现比自己想象中雄心勃勃 10 倍、甚至 100 倍的目标。你可能一直在限制自己。原因在于，你不仅需要克服自己对模型能力的估计，还需要克服模型对自身能力的估计。如果你能做到这一点，那么你很少会真正受阻于模型能否完成工作。真正的瓶颈将变成：你如何验证它的工作、如何对结果做出决策，以及在不值得继续时如何果断终止。因此，这篇文章主要讨论的就是这些问题。

## The engine and the motor

Starting around 1900, US factories began swapping steam engines for electric motors. But many kept the old layout which was line shafts and belts running through the building and multiple floors to keep every machine close to a shaft. Productivity didn't change much!

从 1900 年左右开始，美国的工厂陆续用电动机替换蒸汽机。但许多工厂保留了旧有的布局：通过贯穿整栋建筑、甚至多个楼层的传动轴和皮带，把动力传递给各台机器。每台机器都必须被安排在靠近传动轴的地方。结果是，生产效率并没有发生太大变化！

It wasn't until the 1920s that factories were widely built around the motor (one per machine), single stories, and layouts designed for the workflow. The economic historian Paul David uses this example in his 1990 paper The Dynamo and the Computer to explain why computers were also failing to turn up in productivity stats.

直到 20 世纪 20 年代，工厂才开始广泛采用围绕电动机重新设计的布局：每台机器配备独立电动机，工厂改为单层建筑，并根据实际工作流程重新安排机器的位置。经济史学家 Paul David 在 1990 年发表的论文《发电机与计算机》（The Dynamo and the Computer）中，借助这个例子解释了一个问题：为什么计算机的普及，同样没有立即体现在生产率统计数据中？

If you put a new motor in the same building as the old engine, you get the same old results.

如果你只是在一栋按照旧蒸汽机设计的厂房里安装一台新电动机，最终得到的仍然是旧时代的生产效率。

The common take is about process. David's explanation is partly economic: it often didn't pay to replace a plant that still worked. The factory owners weren't stupid. But I think there's a lesson about courage here for us, because trying a new design now costs far less than rebuilding a factory.

通常，人们会把这个现象归结为流程问题。但 David 的解释还涉及经济因素：对于一座仍然能够正常运转的工厂，彻底改造它未必划算。工厂老板并不愚蠢。不过，我认为这里还有一个关于勇气的教训：与重建一座工厂相比，如今尝试一种全新的设计，成本已经低得多。

Swapping the engine still feels like the obvious choice, and a completely new design still feels unreasonable. Every week, I see teams do the same with agents: "We'll get a 3x speedup, this is going to take 30 days instead of 90." They keep the same plan, same three features, but faster. They give the agent the same small task they'd give an intern, and judge it by its performance on that.

更换动力源仍然是显而易见的选择，而彻底重新设计整个系统，依然让人觉得不切实际。每周我都会看到团队在 Agent 身上重复同样的事情：「我们可以获得 3 倍的效率提升。原本需要 90 天的事情，现在只需要 30 天。」他们保留原来的计划、原来的三个功能，只是让它们更快完成。他们给 Agent 安排的任务，和过去交给实习生的任务完全一样，然后再根据 Agent 在这些任务上的表现来评价它。

Astro Teller, who runs X, Alphabet's moonshot factory, has been saying for years that a 10x improvement is often easier than a 10% one. A 10% improvement is in the same framework, but a 10x is a different framework. There was a time when this was advice for a few moonshot teams. It's now normal for any team building a product.

在 Alphabet 旗下登月计划工厂 X 的负责人 Astro Teller，多年来一直强调一个观点：实现 10 倍的改进，有时比实现 10% 的改进更容易。10% 的改进仍然处于原有框架之内，而 10 倍的改进意味着换一个框架。过去，这种建议主要是给少数从事突破性创新的团队的。如今，它已经成为任何一支构建产品的团队都应该考虑的事情。

So the essay says plainly: be more ambitious than feels reasonable with agents. Often, you can get the 10x or 100x version of your goal with today's models, but both you and the model think it won't work. We'll explore why and what you have to build to make sure it doesn't end up as scaled-up slop.

所以，这篇文章想明确地告诉你：使用 Agent 时，你应该比自己觉得合理的程度更加雄心勃勃。借助今天的模型，你往往已经能够实现目标的 10 倍甚至 100 倍版本。但问题是，你和模型可能都认为这件事做不到。接下来，我们将讨论为什么会这样，以及你需要建立什么机制，才能避免最终得到的只是规模更大的低质量产物（Slop）。

10x production is easy these days, but I'd say 10x validated production is the goal now. By validation, I mean doing well on three things: verifying that the work is right, deciding whether it's worth shipping and killing it when it isn't.

现在，10 倍产出已经不难了。但我认为，真正的目标应该是：10 倍经过验证的产出（10x validated production）。我所说的验证，包含三个方面：验证工作是否正确；判断成果是否值得发布；当成果不值得继续时，果断终止它。

Colleague Felix Rieseberg's essay, How to be more ambitious: A tutorial for humans with models, explores a related idea.

我的同事 Felix Rieseberg 写过一篇文章，也讨论了如何让人类与模型合作得更加雄心勃勃：《How to be more ambitious: A tutorial for humans with models》。

![原文配图 / Original illustration](assets/images/01-HYghARTagAAW8ET.jpg)

![原文配图 / Original illustration](assets/images/02-HYgcqgoaQAA0CLq.jpg)

## You're usually the limiting factor

There's a pattern I've seen dozens of times. Someone asks an agent to do something small, benign and bounded. The agent does well, so they feel good and ask it to do another small, benign task. Six months later, they describe the agent as "good for small stuff." Your agent is only "good for small stuff" because that's all you've asked it to do.

我见过几十次这样的情况：有人让 Agent 完成一件小规模、低风险、范围明确的任务。Agent 完成得不错，于是他很满意，接着又让 Agent 做另一件小规模、低风险的任务。六个月之后，他得出的结论是：「这个 Agent 适合做一些小事情。」但实际上，你的 Agent 之所以「只适合做小事情」，只是因为你一直以来只让它做小事情。

We tend to hobble our agents by being under ambitious with the tasks we give them. The job we give an agent is the ceiling for what we can discover about its ability. If we only ever ask for something small, we won't discover the ability to build the more ambitious features or products. If we don't try to discover that ability, it looks like it doesn't exist.

我们经常因为给 Agent 安排的任务缺乏雄心，而人为地限制了它的能力。你交给 Agent 的工作，就是你能够发现它能力的上限。如果你始终只要求它完成一些小任务，就永远无法发现它是否具备构建更复杂功能、更大规模产品的能力。而如果你从来没有尝试发现这种能力，它看起来就好像根本不存在。

Pretend your agent is a superintelligence. It doesn't matter if you believe it's true, just run that superintelligent version of the task. If you assume they have super intelligence (whether you believe that or not), more often than not they can surprise you at what they can complete.

试着假设你的 Agent 是一个超级智能体。你是否真的相信它拥有超级智能，并不重要。重要的是，你可以先按照它拥有这种能力的方式，给它安排任务。即使你并不相信它真的具有超级智能，这种做法也经常能够让它在实际完成任务时给你带来惊喜。

The model's own estimates are another thing to watch out for. Models learned what work is from humans, so at times they just recite our memory of how long things take. The same inheritance makes models modest about scope. Sometimes it's an intelligent thing to do, but often it's just the reflex of cautious humans who wrote the texts they learned from.

另一个需要注意的问题，是模型对自身能力的估计。模型是通过人类的文本学习什么是工作、工作需要多长时间的。因此，它有时只是在复述人类对于工作量和时间成本的既有认识。这种继承关系，也使得模型在任务范围上往往显得过于保守。有时候，这确实是一种合理的判断。但更多时候，它只不过是在重复那些谨慎的人类作者所形成的条件反射。

You should push models further than even they might suggest they can go. So there are two estimates to get past: both yours and the model's. Give the agent the bigger goal, guardrails, and a clear definition of done. Don't script the steps. Let a real thought-out check help decide.

你应该推动模型去尝试比它自己建议的范围更大的事情。因此，你需要突破两种估计：你自己对 Agent 能力的估计，以及 Agent 对自身能力的估计。给 Agent 一个更大的目标，同时提供必要的约束条件（Guardrails）、清晰的完成标准（Definition of Done）。不要替它逐步编排所有执行步骤。让它自己思考如何完成任务，再通过真正有思考含量的检查来判断结果。

![原文配图 / Original illustration](assets/images/03-HYgdotjaQAEechp.png)

## Slop also scales

This subject is awkwardly symmetric: any factor that reduces the cost of getting things right also reduces the cost of getting things wrong --- and, actually, more than reduces it, because no one is validating anything. There is plenty of evidence that slop is now 1000x cheaper to build than it was two years ago.

这个问题存在一种令人尴尬的对称性：任何能够降低正确成果生产成本的因素，也会降低错误成果的生产成本。而且，错误成果的成本下降幅度可能更大，因为人们根本没有对这些成果进行验证。有大量迹象表明，如今生产低质量的 AI 内容，比两年前便宜了 1000 倍。

Ambition sets the target you're after and verification helps the agent know how well it's reached it.

雄心决定你想要达到什么目标，而验证则帮助 Agent 知道自己究竟完成得有多好。

In fact, we've seen this before. It was some decades after the invention of the printing press that books became cheap, but it took the same amount of time for confident gibberish to also become cheap. And then it took another couple centuries to build the infrastructure for validating good books (editors, trustworthy publishers, eventually peer-reviewed scientific publications) --- the bottleneck moved from production to validation.

实际上，这种情况以前也出现过。印刷术发明之后，书籍花了几十年才真正变得廉价。但充满自信的胡言乱语，同样只花了差不多的时间就变得廉价了。此后，人类又花了几个世纪，才逐渐建立起验证优秀书籍的基础设施：编辑制度、可信赖的出版商，以及最终发展起来的同行评审科学出版体系。瓶颈从生产转移到了验证。

For product teams, validation means more than the tests passing.

对于产品团队来说，验证意味着的不仅仅是自动化测试通过。

Many of the "AI just produces slop" complaints I hear are from orgs who don't have a spec for what "good" is, so there's nothing to check the result against and the model guesses.

我听到很多人抱怨「AI 只会生产垃圾」，但其中很多组织其实根本没有定义什么才算「好」。没有明确的质量标准，也就没有办法检查结果。于是模型只能自行猜测。

If an agent wrote fifty reasonable-looking features for you, how many of those would you be able to ship to production this Friday and say "this is my product, I stand by it"? Not fifty. That's your real velocity.

假设 Agent 为你编写了 50 个看起来都很合理的功能。这 50 个功能中，有多少个是你敢于在本周五发布到生产环境，并且能够坦然地说「这就是我的产品，我愿意为它负责」的？肯定不是 50 个。这才是你真正的生产速度。

![原文配图 / Original illustration](assets/images/04-HYgdzgya8AAhK0Q.jpg)

![原文配图 / Original illustration](assets/images/05-HYgUsgEaQAAgtL7.png)

## The ladder: 2x, 5x, 10x, 100x

When I get asked how to be more ambitious, I ask the person to choose a multiplier. Not as a productivity statement, but as a question: if this was 2x, 5x, 10x or 100x cheaper to make, what would I do? What is helpful about using multipliers is that they break at different points.

每当有人问我应该如何变得更加雄心勃勃时，我会让他选择一个倍数。这不是在问生产效率能提高多少，而是在问：如果某件事情的实现成本降低到原来的 1/2、1/5、1/10，甚至 1/100，我会做什么？使用倍数思考的好处在于，不同的倍数会在不同的地方遇到瓶颈。

You can't get to 5x if you just double down on the 2x approach. You have to change something. What that something is is a sign of where the bottleneck actually is.

你不能仅仅通过加倍执行原来的 2 倍方案，就达到 5 倍的效果。你必须改变某些东西。而你需要改变的东西，恰恰能够告诉你，真正的瓶颈在哪里。

The bottleneck column is really a plot of the next few years of software. Two rows line up with Felix's framing: 2x (doing the same thing faster) is his Speed, and 100x (asking different questions) is close to his Range.

这里的瓶颈实际上描绘了未来几年软件开发的发展方向。其中有两个层次与 Felix 的分类相对应：2 倍------做同样的事情，只是更快------对应他所说的 Speed（速度）；100 倍------开始提出完全不同的问题------接近他所说的 Range（范围）。

Every zero is a new bottleneck to go hunt. Ambition is the habit of finding the bottleneck.

每出现一个新的零，就意味着你需要寻找一个新的瓶颈。雄心，就是不断寻找瓶颈的习惯。

A few takeaways from the table above:

从上面的表格中，可以得到几个结论：

Most people I talk to are at 2x but they think they're at 10x. I don't mean this as a criticism. 2x is real and important, and that's where everyone starts. But if a team is at 2x but thinks they're at 10x, they'll never build the verification needed to be at 10x, then conclude that AI just produces slop.

我接触的大多数人实际上只处于 2 倍阶段，却认为自己已经达到了 10 倍。我并不是在批评他们。2 倍是真实而且重要的进步，每个人都是从这里开始的。但如果一个团队实际上只达到了 2 倍，却认为自己已经达到了 10 倍，那么他们就永远不会建立达到 10 倍所需要的验证机制。最后，他们会得出一个结论：AI 只会生产低质量内容。

Start with the hardest version you can check. You can skip rungs, but you can't skip the checks. A team that jumps straight to twenty experiments but doesn't have a way to coordinate them will get eaten alive by coordination problems. A team that tries 10x but doesn't have automated validation will get eaten alive by review problems.

从你能够检查的最困难的版本开始。你可以跳过某些阶梯，但不能跳过验证。一个团队直接开展 20 个实验，却没有协调这些实验的机制，那么他们很快就会被协调成本压垮。另一个团队尝试实现 10 倍产出，却没有自动化验证机制，那么他们很快就会被代码审查和结果检查的成本压垮。

The top two rows are the product world. 2x and 5x are just a faster pair of hands. At 10x, the plan changes. At 100x, the company changes. It's a product problem, not an engineering problem.

最后两个层次才是真正的产品世界。2 倍和 5 倍，只不过是获得了一双更快的手。到了 10 倍，整个计划需要改变。到了 100 倍，公司本身都需要改变。这是一个产品问题，而不是工程问题。

![原文配图 / Original illustration](assets/images/06-HYgd-VRaEAAQml3.jpg)

![原文配图 / Original illustration](assets/images/07-HYgU7EvaIAAYfgh.png)

## Why not tomorrow?

When people talk about ambitious things, it usually translates to a "respectable" discount. "With AI, we can build this in 30 days instead of 90." Everyone nods. It sounds ambitious, but it's usually a 3x efficiency gain on a human-typing approach, and nobody questions why it can't be done in three days.

当人们讨论雄心勃勃的计划时，通常最终会给出一个「看起来比较体面」的折扣：「有了 AI，我们可以把原本需要 90 天的工作缩短到 30 天。」所有人都会点头。这听起来很有雄心，但实际上通常只是在原有的人类手工开发方式上，实现了 3 倍的效率提升。而没有人继续追问：为什么这件事不能在三天内完成？

Estimates are a recollection of the past. Everything you've ever heard about "how long something takes" is a series of stories based on how many sprints it took to do the same thing before, which were based on how long it takes a human to type. But if implementation costs go down, your estimates don't update automatically; they just get discounted.

我们对时间的估计，本质上是对过去经验的回忆。你听说过的所有关于「某件事情需要多长时间」的说法，实际上都是一系列历史经验：过去完成同样的事情需要多少个 Sprint，而这些时间又是根据人类敲代码需要多长时间估算出来的。但是，当实现成本下降时，你过去的时间估计不会自动更新，它只会被打一个折扣。

Here's an exercise you can use on any individual estimate. Take the estimate and divide by 30: three months becomes three days, three weeks becomes tomorrow. Don't commit to this estimate, instead ask yourself "what would it take to make this happen by (date)?" Write down all the answers, and notice that they fall into three categories:

这里有一个可以用于任何具体时间估算的练习：把原来的时间估计除以 30。三个月变成三天，三周变成明天。不要真的承诺一定能够在这个时间内完成，而是问自己：「要想在这个日期之前完成，我们需要满足什么条件？」然后把所有答案写下来。你会发现，它们通常可以归入三个类别。

Let's take a very boring example: adding SSO to support enterprise customers. The project is scoped for a quarter. Divided by 30, it's clear that the development portion isn't the constraint --- an agent can have a working integration with a test IdP in a day. The real constraints are security review and coordination with your enterprise customers' IT admins. You can start on those today.

举一个非常普通的例子：为企业客户增加 SSO（单点登录）支持。这个项目原本计划耗时一个季度。如果把时间除以 30，你就会发现，开发本身已经不是主要限制了。Agent 可以在一天内，基于一个测试身份提供商（IdP）完成可用的集成。真正的限制是安全审查，以及与企业客户的 IT 管理员协调。这些事情，你今天就可以开始推进。

The assumed constraint is a two-round design doc process, designed for a feature you couldn't prototype. The missing verification is automated tests against real IdP sandboxes. It might take two weeks instead of three days, but it definitely isn't a quarter, and now you know why.

原计划中还有一个默认限制：需要经过两轮设计文档评审。这种流程是为那些无法快速制作原型的功能设计的。目前缺少的验证手段，则是针对真实 IdP 沙箱环境的自动化测试。最终，这件事情可能需要两周，而不是三天。但它肯定不需要一个季度。现在，你也终于知道了为什么。

The Empire State Building took about thirteen months to build. In fact, the steel framework went up several floors a week. That wasn't because of some super-human engineering feat; it was because the entire project was designed for speed. Materials were carefully timed to arrive on-site when they were needed. Components were pre-cut and designed for a fast assembly. Work was coordinated so that workers weren't waiting on each other. Speed was a property of the plan, not of the people.

帝国大厦的建造大约花了 13 个月。实际上，它的钢结构框架每周可以向上建造好几层。这并不是因为工程师拥有某种超人的工程技术，而是因为整个项目从一开始就是围绕速度进行设计的。材料经过精确安排，在需要的时候才运抵现场。建筑构件提前切割，并且按照快速组装的要求设计。不同工种之间的工作经过协调，避免工人互相等待。速度是整个计划的属性，而不是人的属性。

A few caveats. First, don't see this as a commitment; it's an experiment. Try the "tomorrow" version under the radar. At minimum, it will show you where the three weeks of work was. It's better than you can hope for with most estimates. Second, remember that speed matters because of what it means. If you can ship in a day instead of a month, you'll have a month of real users, not a month of speculating.

这里有几点需要说明。首先，不要把这个练习当作承诺，而应该把它当作一次实验。尝试在不引人注意的情况下，做一个「明天就完成」的版本。至少，它能够让你看清楚，原本那三周的工作究竟花在了什么地方。这已经比大多数时间估算能够带来的认知更有价值。其次，要记住速度为什么重要。如果你能够在一天内发布原本需要一个月才能发布的产品，你就能获得一个月真实用户的反馈，而不是一个月的猜测。

Speed isn't the point. It gets you evidence sooner, so you can decide sooner what to keep and what to kill.

速度本身不是目的。它让你更早获得证据，从而更早决定保留什么、淘汰什么。

![原文配图 / Original illustration](assets/images/08-HYgVFTkbcAAIiaT.png)

![原文配图 / Original illustration](assets/images/09-HYgeGXTbwAAgG4O.png)

## Product ambition 1: Clear out your agreed-upon backlog

All product teams have a backlog. The backlog is a prioritized list of items that have been specified, estimated, and agreed upon. Your backlog is a list of things you already decided were worth doing, and then didn't. It was a capacity issue, and that capacity changed.

所有产品团队都有一个 Backlog（待办事项列表）。它是一份经过优先级排序、需求描述、工作量估算，并且已经获得团队共识的任务清单。换句话说，你的 Backlog 是一份你已经决定值得做、却一直没有做的事情的清单。过去，这是产能不足的问题。而现在，产能条件已经发生变化。

Instead of asking "which three can we do next?", the ambitious question is "what would it take to ship the top fifty items on our backlog in a month?" Once you really think about it, you'll see a lot of things that stand in the way of next month's top fifty. Fifty code reviews. Vague specifications ("improve onboarding"). Conflicting requirements. Customers who can't absorb fifty changes. None of these are "write the code."

因此，不要再问：「接下来我们可以做哪三个功能？」真正有雄心的问题应该是：「要怎样才能在一个月内，把待办列表中优先级最高的 50 项全部发布？」当你认真思考这个问题时，就会发现有很多因素阻碍着你完成这 50 项任务：50 次代码审查；模糊的需求描述，例如「改善新用户引导」；相互冲突的需求；无法一次性接受 50 项改动的客户。这些问题没有一个属于「编写代码」。

Try organizing your backlog by priority, but also by risk and verification.

试着按照三个维度整理你的 Backlog：优先级（Priority）、风险（Risk）和验证方式（Verification）。

So much of the backlog is the top left. Teams often go years without working on it because it feels too small to bring up in sprint planning. Many companies try to make up for it with a yearly "fixit week". But with agents and good verification you can make this a nightly habit. The point isn't to ship 50 things for the sake of it. It's to let good verification carry the 45 routine ones, so your judgment goes to the 5 that need it.

你会发现，很多待办事项都集中在优先级高、风险低的区域。团队经常连续几年都不处理这些事情，因为它们太小了，不值得在 Sprint 规划会议上专门提出来。许多公司试图通过每年一次的「修复周」（Fixit Week）来解决这个问题。但有了 Agent 和良好的验证机制之后，你完全可以把它变成每晚都会进行的日常工作。这里的目的不是为了完成 50 个功能而完成 50 个功能，而是让良好的验证机制承担那 45 项常规工作，使你的判断力能够集中在真正需要你处理的另外 5 项事情上。

## Product ambition 2: Experiment 20 times, don't argue once

We've all been here: a meeting to decide on a new onboarding UX, where there are three ideas under consideration. The designer has created two wireframes, and a senior leader has a hard belief in the third. Four meetings over three weeks end with a decision to ship one of the three. The next sprint is spent building that one, and we never find out if the other two ideas would have been better.

我们都经历过这样的场景：团队开会讨论一种新的用户引导体验（Onboarding UX）。目前有三个备选方案。设计师制作了两份线框图，而一位高级管理者则对第三种方案有着坚定的看法。经过三周、四次会议，大家终于决定发布三个方案中的一个。接下来的一个 Sprint 用于实现这个方案。最终，我们永远不知道另外两个方案是否其实更好。

This model made sense when it took a sprint to build a variant. It makes less sense when it takes an afternoon. When build time \< meeting time, don't have the meeting.

当实现一个方案需要一个 Sprint 时，这种工作模式是合理的。但当实现一个方案只需要一个下午时，这种模式就不再合理了。当开发时间小于开会时间时，就不要开这个会。

It's embarrassing to learn, but Ronny Kohavi, who ran personalization at Amazon and Microsoft, says that more than half of the changes Amazon tested didn't move the metrics they were trying to move. And these were changes that had already passed the prioritization filter. Booking.com took this level of humility and embedded it in their product culture. As their engineers describe it, they're running over a thousand tests at any given time.

有一个事实可能令人尴尬。曾经负责 Amazon 和 Microsoft 个性化业务的 Ronny Kohavi 指出，Amazon 测试过的改动中，超过一半并没有让他们试图改善的指标发生变化。而这些改动，已经通过了最初的优先级筛选。Booking.com 则把这种谦逊的态度融入了自己的产品文化。根据他们的工程师介绍，他们在任何一个时刻都可能同时运行一千多个实验。

But we aren't all Booking.com. In the past, this was a good enough answer. But now that build time is no longer the constraint, the only legitimate objection is "but you probably don't have enough traffic to run twenty different A/B tests". Which is true. So don't. But test in a funnel. Use a cheaper test at each stage:

当然，我们并不是 Booking.com。过去，这可以作为一个合理的理由。但现在，开发时间已经不再是主要限制因素。唯一真正合理的反对意见是：「可是，你可能没有足够的流量同时开展 20 个不同的 A/B 测试。」这确实如此。所以，不要直接做 20 个 A/B 测试，而应该采用漏斗式测试，在每个阶段使用成本更低的测试方法：

Build ten real prototypes, not wireframes. They should be real code, with a working UI, real backend interactions, running in a sandbox.

第一步：构建 10 个真正的原型，而不是线框图。它们应该是真正的代码，具备可以工作的 UI、真实的后端交互，并且能够在沙箱环境中运行。

Dogfood all ten for a day. Chances are you'll kill five of them, and probably for reasons you wouldn't have imagined from the wireframes.

第二步：自己使用这 10 个原型一天（Dogfooding，即让开发团队自己实际使用产品）。你很可能会淘汰其中的 5 个，而且淘汰它们的原因，很可能是你仅仅通过线框图根本无法想象到的。

Run five real-user tests for each of the remaining. The classic Jakob Nielsen wisdom that you find most usability problems when you test five users still holds up, though he has always been more focused on the cheap iterations than the number five.

第三步：对剩余的 5 个原型分别开展 5 人用户测试。经典的 Jakob Nielsen 研究指出，测试 5 名用户就能够发现大多数可用性问题。这个经验依然成立。不过，他一直以来强调的其实是低成本、快速迭代，而不只是数字上的「5」。

Test the final two or three with a fake-door or small cohort test and track early metrics.

第四步：对最后的 2～3 个方案进行假门测试（Fake-door Test）或小规模用户群测试，并跟踪早期指标。

A/B test the final one against the current version, with the traffic you have.

第五步：使用现有流量，对最终方案开展 A/B 测试，与当前版本进行比较。

Most ideas get cut at the top, in the dogfooding and five-user-test stage. You're not a spec-writer anymore. You're designing the test funnel, setting the thresholds and success criteria. The prototype is your spec. The learning log becomes your PRD.

大多数想法实际上会在漏斗的前端被淘汰，尤其是在团队自己使用原型以及五人用户测试的阶段。你不再只是一个撰写需求文档的人。你正在设计整个测试漏斗，设定测试门槛和成功标准。原型就是你的需求规范（Spec），而学习记录（Learning Log）则成为你的产品需求文档（PRD）。

## Product ambition 3: Build what you don't know

Product orgs often have a list of possible features they might do in the future. Should we have a public API? Should we build a mobile app? Three of our competitors have done a Slack integration, so should we?

产品组织通常会有一份未来可能开发的功能清单。例如：我们是否应该提供公开 API？是否应该开发移动应用？三个竞争对手都已经做了 Slack 集成，我们是不是也应该做？

It sits in the planning docs for months or years. In the past, the cost of discovery was nearly equal to the cost of commitment. So we made decisions by arguing and analogizing. "Competitor X has this, so we should do this too." Analogy, not data. They're going all-in for their users. But now, the cost of discovery is almost zero. Just build a decent guess, flag it, show it to the users who asked for it, and you know a week later.

这些问题可能会在规划文档中停留几个月，甚至几年。过去，探索一个想法的成本几乎等于真正承诺开发它的成本。因此，我们只能通过争论和类比来做决定：「竞争对手 X 有这个功能，所以我们也应该有。」这是基于类比，而不是基于数据。但现在，探索的成本几乎已经降到了零。你只需要做一个足够好的猜测，把它标记为实验性功能，展示给那些曾经提出过这个需求的用户，然后一周之后，你就能知道结果。

Being cheap to build means being cheap to know. Now, for the real counter and counter-counter-argument: being cheap to build does not mean being cheap to maintain. Every feature you build, you're also adding support ticket volume, documentation, edge cases, security exposure, and one more thing that your users are going to ignore. It's rare for a product to be expensive to build, but it's common for a product to be expensive to maintain. That means that any organization that builds everything that's cheap to build is quickly going to be left with a bunch of features, a bunch of confusion, and a bunch of incomprehensible product.

构建成本低，就意味着获取认知的成本也低。不过，这里有一个真正值得反驳的观点：构建成本低，并不意味着维护成本也低。你每增加一个功能，就同时增加了用户支持工单、文档维护、边界情况和特殊处理、安全风险，以及一个可能被用户忽略的功能。对于一个产品来说，开发成本很高的情况已经越来越少见，但维护成本很高的情况却非常普遍。这意味着，任何一个把「只要开发便宜就什么都做」当作原则的组织，很快都会被大量功能、大量困惑，以及难以理解的产品所拖垮。

Code is cheap. Promises aren't.

代码很便宜，但承诺并不便宜。

Here's a path forward that explicitly distinguishes between build for learning and build for maintaining:

这里有一种明确区分「为了学习而构建」和「为了长期维护而构建」的方法：

Put your metrics upfront: "If 15% of requesters are actively using this weekly after 30 days, we'll keep it." Document the metric. Date it. Before you launch.

第一，提前设定指标。例如：「如果 30 天之后，至少有 15% 的需求提出者每周都在积极使用这个功能，我们就保留它。」在发布之前，就把这个指标写下来，并且记录日期。

Put a kill date on it: "If we don't keep it by \[date\], it gets killed." And by default, it gets killed. If you've planned for it, killing is cheap too.

第二，为功能设置淘汰日期（Kill Date）。例如：「如果到了某个日期，我们仍然没有决定保留这个功能，就将它删除。」默认情况下，应该删除。如果你从一开始就做好了这个计划，那么淘汰它的成本也会很低。

Minimize blast radius: Mark it, put it in a cohort, label it "experimental," make it explicit.

第三，尽量缩小影响范围（Blast Radius）。给功能添加标记，只对特定用户群开放，明确标记为「实验性功能」。

Celebrate the kill: Teller's lab at X is famous for incentivizing people to kill their own ideas early, rather than the norm across companies of quietly frowning on it. If killing is a career-impacting activity, nobody is going to really run an experiment.

第四，鼓励主动淘汰自己的想法。X 的 Astro Teller 实验室以鼓励人们尽早淘汰自己的想法而闻名。这与大多数公司的文化形成鲜明对比：在那些公司里，淘汰一个想法通常会被默默地视为失败。如果淘汰一个项目会影响你的职业发展，那么就没有人会真正愿意开展实验。

## Product ambition 4: The next product, the next business

In 1985, Intel was in a deep hole. Their core business --- the memory chip market they'd started in --- was becoming a commodity, an unprofitable death spiral. So Andy Grove asked Gordon Moore the question that is now management legend: if we got fired, and the board hired a new CEO, what would they do? Moore answered instantly: they'd get out of the memory business. Grove then said basically, "why don't we just get up from our desks, walk out of the room, come back in, and do that?"

1985 年，Intel 陷入了严重的困境。它最初起家的核心业务------存储芯片市场------正在逐渐商品化，并陷入一个无法盈利的恶性循环。于是，Andy Grove 向 Gordon Moore 提出了一个如今已经成为管理学经典的问题：「如果我们被解雇了，董事会聘请了一位新的 CEO，那么他会怎么做？」Moore 立即回答：「他会退出存储器业务。」Grove 随即提出了一个大意如下的问题：「那我们为什么不直接从办公桌前站起来，走出这个房间，然后重新走进来，直接做这件事呢？」

And that's how Intel became a microprocessor business. That's the 100x question: what would a new team in your market build? Not another feature --- but a new product if you started today?

于是，Intel 转型成为了一家微处理器公司。这就是所谓的 100 倍问题：如果今天有一支全新的团队进入你的市场，他们会构建什么？不是再增加一个功能，而是：如果从今天开始重新创业，你会构建一个怎样的新产品？

Look at the internal tools that are secretly products (Slack started as a chat tool for a failing game studio, Basecamp as a project tool for a web design agency), and at the workarounds your customers run around you: the Monday CSV export, the Zapier automation, the intern manually porting data between your product and the other one. Every workaround is a half-assed product someone really needed.

看看那些实际上是隐藏产品的内部工具：Slack 最初是一个濒临失败的游戏工作室内部使用的聊天工具；Basecamp 最初是一个网页设计公司的项目管理工具。再看看你的客户为了绕过现有产品，自己建立了哪些工作流程：每周一手动导出的 CSV 文件、Zapier 自动化流程、实习生手动在你的产品和另一个产品之间搬运数据。每一种变通方案（Workaround），都意味着有人确实需要某种产品，而他们不得不自己拼凑出一个勉强可用的版本。

And look at the startup that'd run you out of town. Imagine you were a startup today. How'd you pitch the company that'd take you out of business? Imagine that startup had a small team, and AI agents built into the core. Now imagine what that startup's early prototype would look like. Not a strategy slide deck, but a piece of code that you prototype over a few weeks, with one or two engineers. Run that up against your product and see what you learn. If you learn that someone could build a better product, that's the single most important thing you learn this year. It's way better to learn that than to watch someone's launch. Build the company that'll replace you before someone else does.

再想想那个可能把你赶出市场的创业公司。假设你今天就是一家创业公司的创始人，你会如何描述那家最终能够让你破产的公司？假设这家公司只有一支小团队，并且从一开始就把 AI Agent 融入了核心业务。再想象一下，这家公司的早期原型会是什么样子。不要做一份战略幻灯片，而是用一两名工程师，在几周内真正编写一份原型代码。然后把它放在你的产品旁边进行比较，看看你能从中学到什么。如果你发现别人真的能够构建出更好的产品，那么这可能是你今年能够获得的最重要的认知。这比等到竞争对手正式发布产品之后才发现问题，要好得多。在别人取代你之前，先构建那个将来会取代你的公司。

Obviously you can fool yourself here. It's still hard work to do the expensive parts: distribution, trust, sales, support, and a thousand other judgment calls on what not to build. Building was never the only hard part. Now it's a much smaller one. Now, you don't have to raise money or spin up a division to explore if a new idea is worth the expensive parts.

当然，你也可能在这个过程中欺骗自己。那些真正昂贵的事情依然很难：产品分发、用户信任、销售、客户支持，以及成千上万个关于「不应该构建什么」的判断。构建从来都不是唯一困难的部分。只是现在，它已经变成了一个小得多的困难。你不再需要为了探索一个新想法是否值得投入那些昂贵的工作，就先融资或者成立一个新的事业部门。

## What actually stops you at 10x and 100x

As building gets cheaper, the constraint moves to verifying the work, deciding what deserves to ship, and killing what doesn't. Agents can help with all three, but people still own the judgment. This is the factory floor we opened with. Spin up the motor, leave the floor alone, and here's where you run into the walls.

随着构建成本下降，约束条件会转移到其他地方：验证工作；决定哪些成果值得发布；淘汰那些不值得继续的成果。Agent 可以帮助你完成这三件事，但最终仍然需要由人类承担判断责任。这就回到了文章开头的工厂。你已经安装了新的电动机，但现在需要看看，自己会在哪些地方撞上新的墙壁。

Lean manufacturing has a great phrase for the second row: "inventory". The stuff that's done, but hasn't shipped yet. Not a great thing to leave sitting there, not going anywhere, until it expires. Many of the teams taking this path are about to find out they're actually operating a warehouse.

精益制造（Lean Manufacturing）中有一个很适合描述第二个问题的词：「库存」（Inventory）。也就是那些已经完成，却还没有发布的东西。把这些东西放在那里，既没有产生价值，也没有继续前进，直到最终失去价值，并不是一件好事。我认为，许多正在走上这条道路的团队，很快就会发现自己实际上是在经营一家仓库。

The row I think about most is the last one. When it was expensive to build, scarcity did a lot of our decision-making for us. It made sense that we didn't build everything. Now we don't have to rely on scarcity. We need new ways to force discipline, and they're all rooted in humans with judgment, and the guts to use it.

我最关心的是表格中的最后一行。过去，构建成本很高，因此稀缺性在很大程度上替我们做出了决策。我们不可能什么都做，所以自然会有所取舍。但现在，我们不必再依赖稀缺性来约束自己了。我们需要建立新的纪律机制，而这些机制都建立在两个基础之上：人类的判断力，以及真正敢于运用这种判断力的勇气。

The stuff you choose not to build is the product.

你选择不去构建的那些东西，才是产品本身。

## Earning each zero

Track one signal for each constraint: revert rate for verification, time from evidence to decision for deciding, and the share of missed-threshold experiments you actually kill on time for killing.

针对每一种约束，我建议跟踪一个对应的指标：验证环节看回滚率（Revert Rate）；决策环节看从获得证据到做出决策所花费的时间；淘汰环节看未达到预设门槛的实验中，实际按时被终止的比例。

Revert rate is your slop meter, so watch it first.

回滚率是你的低质量产出监测指标（Slop Meter），所以应该首先关注它。

If you're adding a zero and the revert rate is climbing, go back a level and build the checks you skipped. Only add zeros as fast as your checks can keep up.

如果你正在尝试把产出提升一个数量级，但回滚率却不断上升，那么你就应该退回上一个层级，建立之前跳过的验证机制。只有当你的验证机制能够跟上时，你才应该继续增加一个零。

## Keep an impossible list

Keep an IMPOSSIBLE.md in your repo: what your agent tried and failed at, with the task, the prompt, the context and the check that failed. When someone asks you, "but can the AI really make the leap?", the best thing you can say is your impossible list and how your list has evolved.

在你的代码仓库中，建立一个名为 IMPOSSIBLE.md 的文件。记录 Agent 曾经尝试但失败的任务，包括任务本身、使用的 Prompt、当时提供的上下文，以及最终失败的检查项目。当有人问你「AI 真的能够实现那种飞跃吗？」你最好的回答，就是展示这份不可能清单，以及它随着时间发生的变化。

Models are changing every few months. If someone says confidently "this agent can't do X" it's likely that in three months they will be wrong. The next time you re-run your impossible list, try a better input and a better check, because many things that are impossible are simply underspecified.

模型每隔几个月就会发生变化。如果有人非常肯定地说「这个 Agent 不可能完成 X」，那么三个月之后，他很可能就错了。下一次重新运行这份不可能清单时，尝试提供更好的输入和更好的检查方式。因为很多看起来不可能的事情，其实只是需求描述得不够明确。

Your impossible list tests both estimates, yours and the model's, against what actually happened. As models and your checks improve, rerun it and let your ambition rise with the results.

这份不可能清单能够同时检验两种估计：你对 Agent 能力的估计，以及 Agent 对自身能力的估计。随着模型和验证机制不断改善，你应该重新运行这些任务，并根据实际结果不断提高自己的雄心。

Some prompts I'd use to push a plan:

下面是一些我会用来推动计划的提示语：

## Move the machines

Pick a project soon, ideally one you've been putting off because it seems too big. Take the estimate and divide it by a number like 30. Then ask what would have to be true to hit that date. Write down everything in the way.

尽快选择一个项目。最好选择一个你一直拖延、因为觉得它太庞大的项目。把原来的时间估计除以一个数字，例如 30。然后问自己：「如果要在这个时间内完成，需要满足什么条件？」把所有阻碍列出来。

Start on those today. Some of it will be there because building used to be slow. Try the project without those steps. The rest will be checks you don't have yet. Build those first. Then give the agent the goal, along with guardrails, a clear definition of done and a way to check its work. See how far it gets.

今天就开始处理这些阻碍。其中有些阻碍，只是因为过去构建东西太慢而形成的。尝试绕开这些步骤，直接开展项目。剩下的阻碍，则可能是你目前还没有的验证机制。先把这些验证机制建立起来。然后，把目标交给 Agent，同时提供必要的约束条件（Guardrails）、清晰的完成标准（Definition of Done），以及检查工作成果的方法。看看它能够走多远。

If it works, try something bigger! If it doesn't, find out why.

如果成功了，就尝试更大的事情！如果失败了，就找出原因。

Maybe the goal was vague, the checks were missing or the model can't do it yet. Fix what you can, add the rest to IMPOSSIBLE.md, and try again when the next model comes out. Keep an eye on your revert rate, how long decisions take, and whether you kill things on time. If reverts start climbing, fix your checks before you add another zero.

也许是目标不够明确，也许是缺少必要的检查机制，也可能是当前模型确实还无法完成。修复你能够修复的问题，把剩余的问题加入 IMPOSSIBLE.md，然后等下一个模型发布时再试一次。持续关注回滚率、决策需要多长时间，以及是否按时淘汰那些没有达到预设目标的实验。如果回滚率开始上升，那么在增加下一个数量级之前，先修复你的验证机制。

Electric motors helped factories, but many still had layouts built around the old shafts. To get more out of the motors, they had to move the machines.

电动机帮助工厂提高了生产效率，但许多工厂仍然保留着围绕旧传动轴设计的布局。为了真正从电动机中获得更多价值，他们必须移动机器，重新设计整个工厂。

Your plan was probably made when building was expensive. Before you ask an agent to do it faster, ask if you'd still make the same plan today. If you wouldn't, start there.

你的计划，很可能是在构建成本还很高的时候制定的。在让 Agent 帮你更快执行原计划之前，先问自己：如果今天重新开始，你还会制定同样的计划吗？如果不会，那么就从这里开始。

I know I'm writing this from the perspective of someone at an AI lab and most folks have to think about a token budget. I'm not suggesting you burn through these. Pick one ambitious task on your existing plan that would teach you most about what your agent can do and start there.

我知道，自己是在一家 AI 实验室的视角下写这篇文章的，而大多数人都需要考虑 Token 预算。我并不是建议你毫无节制地消耗 Token。从你现有计划中，选择一项最有雄心、同时又最能够帮助你理解 Agent 能力的任务，从那里开始就可以了。

![原文配图 / Original illustration](assets/images/10-HYgeNnnaoAAOJR4.png)

![原文配图 / Original illustration](assets/images/11-HYgVLenaUAATz-A.png)

![原文配图 / Original illustration](assets/images/12-HYgeaPLbMAATQGc.png)

![原文配图 / Original illustration](assets/images/13-HYgekgkbEAASg2b.png)

![原文配图 / Original illustration](assets/images/14-HYgVTVxa8AAW9nq.png)

![原文配图 / Original illustration](assets/images/15-HYgez_Vb0AA1EQu.png)

![原文配图 / Original illustration](assets/images/16-HYgVZINagAAUlFb.png)

![原文配图 / Original illustration](assets/images/17-HYgfJm-awAAWY1W.jpg)

![原文配图 / Original illustration](assets/images/18-HYgbRZJbcAA0XrI.png)

![文章末尾配图 / Final illustration](assets/images/19-HYg8-c4bcAAYTQJ.png)
