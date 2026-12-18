#!/usr/bin/env python3
"""Batch 2: Generate article content for pages 11-20 and run conversion."""
import subprocess
from pathlib import Path

ARTICLES = {}

ARTICLES["proposal被打回来怎么办-导师反馈后的修改策略-论文lab.html"] = '''<article class="article-content">
  <p class="article-lead">Proposal被打回不代表你的研究方向有问题，更多时候是表达和论证方式的问题。这篇文章从导师的评审视角出发，帮你理解反馈背后的真正含义，并提供一套系统的修改流程。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#decode">解码导师反馈</a></li>
      <li><a href="#priority">修改优先级排序</a></li>
      <li><a href="#workflow">高效修改工作流</a></li>
      <li><a href="#resubmit">重新提交的注意事项</a></li>
    </ol>
  </nav>

  <h2 id="decode">解码导师反馈</h2>
  <p>导师的反馈通常分为三个层次：结构性问题（需要重新组织论证逻辑）、内容性问题（需要补充或修正论证）和表达性问题（需要改进学术写作）。先判断你收到的反馈属于哪个层次，这决定了你的修改策略。</p>
  <p>如果导师说"你的逻辑不清楚"或"我不明白你要做什么"，这通常是结构性问题。如果说"你需要更多文献支撑"或"方法论不够充分"，这是内容性问题。如果说"语言需要改进"或"格式不规范"，这是表达性问题。</p>

  <div class="article-callout"><strong>重要提醒</strong><br>不要急着改。先花一天时间消化反馈，确保你真正理解导师的意思。如果有不确定的地方，发邮件或约会面确认，这比改错方向要高效得多。</div>

  <h2 id="priority">修改优先级排序</h2>
  <p>修改应该从最根本的问题开始。先解决结构性问题（如果有的话），再处理内容性问题，最后修改表达。如果你在结构还有问题的情况下先去润色语言，等结构改好后那些润色可能全要重来。</p>
  <p>把导师的所有反馈意见列成清单，标注优先级。对每条反馈写一个简短的修改方案。这个清单就是你的修改路线图。</p>

  <h2 id="workflow">高效修改工作流</h2>
  <p><strong>第一步：写修改提纲。</strong>不要直接在原文上改。先写一个修改提纲，说明每个部分你打算怎么调整。这能帮你从全局视角审视修改方案。</p>
  <p><strong>第二步：分块修改。</strong>每次只修改一个部分。修改完一个部分后，检查它与前后部分的逻辑衔接是否顺畅。</p>
  <p><strong>第三步：自查。</strong>修改完成后，对照导师的反馈清单逐条检查，确保每条都有回应。</p>
  <p><strong>第四步：找人读。</strong>如果可能，请同学或朋友读一遍你的修改版。一个新鲜的眼光往往能发现你自己忽略的问题。</p>

  <h2 id="resubmit">重新提交的注意事项</h2>
  <p>重新提交时，附上一份简短的修改说明（Response Memo），列出导师提出的每个问题以及你的修改方式。这不仅展示了你的专业态度，也帮助导师快速了解你做了哪些改动。</p>
  <p>格式可以是简单的表格：左栏是导师的反馈，右栏是你的修改方式和位置（页码/段落）。这种清晰的沟通方式会让导师对你印象加分。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["文献综述写成了读书笔记-你缺的是这条逻辑链-literature-review进阶.html"] = '''<article class="article-content">
  <p class="article-lead">很多同学的Literature Review读起来像一份读书笔记："A研究了X，发现了Y。B也研究了X，发现了Z。"导师一看就知道你只是在堆砌文献，缺少一条贯穿全文的逻辑链。这篇文章教你如何从"描述型"LR升级到"论证型"LR。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#problem">读书笔记式LR的问题在哪</a></li>
      <li><a href="#logic-chain">什么是LR的逻辑链</a></li>
      <li><a href="#build">如何搭建逻辑链</a></li>
      <li><a href="#example">改写示例：从描述到论证</a></li>
    </ol>
  </nav>

  <h2 id="problem">读书笔记式LR的问题在哪</h2>
  <p>读书笔记式LR最大的问题是缺少"你的声音"。你只是在转述别人的研究，读者看不到你自己的分析和判断。导师希望在LR中看到的，不是你读了多少文献，而是你如何理解和评价这些文献，以及它们如何指向你的研究问题。</p>
  <p>另一个常见问题是按论文逐篇介绍，而不是按主题或论点组织。好的LR应该是按照你的论证逻辑来组织的，每个部分服务于你的整体论证，而不是每段介绍一篇论文。</p>

  <h2 id="logic-chain">什么是LR的逻辑链</h2>
  <p>逻辑链就是你的LR要讲的"故事"。这个故事的结构通常是：这个领域做了什么（已有研究），还有什么没做或做得不够（Gap），你打算怎么填补这个Gap（你的研究贡献）。</p>
  <p>每一节的文献都应该服务于这条主线。介绍一篇文献时，你不仅要说它发现了什么，还要说它在你的论证中扮演什么角色：是支持你的论点，还是提供了反面证据，还是揭示了一个方法论的局限。</p>

  <div class="article-callout"><strong>逻辑链的三个要素</strong><br>1. 主题句：每段开头用一句话说明这段要论证什么观点。2. 证据：用文献来支持你的观点。3. 过渡：每段结尾衔接下一段的话题。这三个要素串联起来，就是你的逻辑链。</div>

  <h2 id="build">如何搭建逻辑链</h2>
  <p><strong>第一步：确定LR的主要论点。</strong>在开始写之前，列出你的LR需要论证的3-5个核心观点。这些观点应该逻辑递进，最终指向你的Research Gap。</p>
  <p><strong>第二步：为每个论点选择文献。</strong>不是每篇你读过的论文都要写进LR。只选择那些直接支持或挑战你论点的文献。</p>
  <p><strong>第三步：写主题句。</strong>每段以一个主题句开头，直接表明这段的论点。避免以"Author (year) found that..."开头，而是用"Research has consistently shown that..."或"Despite extensive evidence of X, the relationship between X and Y remains contested"。</p>
  <p><strong>第四步：加入批判性分析。</strong>在引用文献后，加入你的评价。指出其方法的局限、结论的适用范围或与其他研究的矛盾。</p>

  <h2 id="example">改写示例：从描述到论证</h2>
  <p><strong>描述型（读书笔记）：</strong>"Smith (2020) studied the impact of green certification on office rents. He used hedonic pricing model and found a 5% premium. Jones (2021) also studied green buildings. She found a 3% premium in the retail sector."</p>
  <p><strong>论证型（逻辑链）：</strong>"A growing body of evidence suggests that green certification commands a rental premium in commercial property markets. Smith (2020) found a 5% premium in the office sector using a hedonic pricing approach. However, the magnitude of this premium appears to vary across property types, with Jones (2021) reporting a more modest 3% premium in retail. This discrepancy raises questions about the sector-specific mechanisms through which sustainability features are valued by tenants."</p>
  <p>注意两者的区别：描述型只是在罗列研究发现，而论证型以你的分析为主线，文献是服务于你的论证的证据。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["你的literature-review写成了reading-list-文献综述不是读书报告-论文写作.html"] = '''<article class="article-content">
  <p class="article-lead">Literature Review和Reading List（读书报告）的区别是什么？简单来说，Reading List是"我读了什么"，Literature Review是"这个领域知道什么、不知道什么、以及我的研究为什么重要"。很多同学的LR本质上还是Reading List，本文帮你理解两者的根本区别并教你如何转变。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#difference">Reading List vs Literature Review</a></li>
      <li><a href="#signs">你的LR是不是Reading List的五个信号</a></li>
      <li><a href="#transform">如何把Reading List变成Literature Review</a></li>
      <li><a href="#structure">LR的正确结构</a></li>
    </ol>
  </nav>

  <h2 id="difference">Reading List vs Literature Review</h2>
  <p>Reading List（注释书目）的目标是记录你读了什么以及每篇论文的主要内容。它按论文组织，每段介绍一篇。Literature Review的目标是通过分析和综合现有文献来论证你的研究的必要性。它按主题或论点组织，每段围绕一个学术观点展开。</p>
  <p>从评审角度看，提交一份Reading List式的LR，说明你还停留在"收集信息"的阶段，尚未进入"分析和综合"的阶段。这是开题阶段最需要跨越的鸿沟。</p>

  <h2 id="signs">你的LR是不是Reading List的五个信号</h2>
  <p><strong>信号一：每段都以一个作者名开头。</strong>"Smith (2020) found..."、"Jones (2021) argued..."。如果你的LR段落结构几乎全是"作者+发现"的模式，那你写的是Reading List。</p>
  <p><strong>信号二：没有对比和批评。</strong>你只是在总结每篇文献的发现，没有对比不同研究之间的异同、评价方法的优劣或指出局限。</p>
  <p><strong>信号三：看不出你自己的观点。</strong>读完你的LR后，读者不知道你对这个领域有什么判断、看法或发现。</p>
  <p><strong>信号四：没有明确的论证主线。</strong>段落之间缺乏逻辑衔接，跳来跳去的感觉。</p>
  <p><strong>信号五：结尾没有引出Research Gap。</strong>LR的终点应该是你的Research Gap。如果你的LR结尾只是"综上所述，以上就是相关文献"，而没有指出"因此，以下问题尚未得到解答"，那你缺少了最关键的部分。</p>

  <div class="article-callout"><strong>自查方法</strong><br>把你LR中所有的作者名字删掉，看剩下的文字是否还能组成一篇有逻辑的文章。如果不能，说明你的写作是围绕论文而不是围绕论点组织的。</div>

  <h2 id="transform">如何把Reading List变成Literature Review</h2>
  <p><strong>步骤一：提取主题。</strong>不要按论文整理笔记，而是按主题。把你读过的所有论文按3-5个主题分类。每个主题对应你LR的一个章节。</p>
  <p><strong>步骤二：写论点。</strong>为每个主题写一句总结性的论点。比如"现有研究表明绿色认证对租金有正向影响，但这一效应的大小在不同物业类型间存在显著差异。"</p>
  <p><strong>步骤三：用文献支撑论点。</strong>在每个主题段落中，引用多篇文献来支持你的论点。不要逐篇介绍，而是将它们编织进你的论证中。</p>
  <p><strong>步骤四：加入过渡和评价。</strong>在段落之间加入过渡句，让主题之间有逻辑衔接。在引用文献后加入批判性评价。</p>

  <h2 id="structure">LR的正确结构</h2>
  <p>一个好的LR通常遵循"漏斗结构"：从宽到窄。第一节覆盖较广的背景理论和概念，中间几节逐步聚焦到与你的研究直接相关的文献，最后一节总结出Research Gap并过渡到你的研究问题。</p>
  <p>每一节内部则遵循"论点-证据-评价-过渡"的结构。这种结构确保你的LR既有深度又有逻辑。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["systematic-literature-review是什么-和普通文献综述别搞混了-slr详解.html"] = '''<article class="article-content">
  <p class="article-lead">Systematic Literature Review (SLR) 和普通的Literature Review是两个完全不同的东西。很多同学把它们混为一谈，导致要么对普通LR要求过高，要么对SLR的严谨性理解不足。本文帮你彻底搞清楚两者的区别。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#what-is">SLR到底是什么</a></li>
      <li><a href="#vs">SLR vs 普通Literature Review</a></li>
      <li><a href="#when">什么时候该用SLR</a></li>
      <li><a href="#steps">SLR的核心步骤</a></li>
    </ol>
  </nav>

  <h2 id="what-is">SLR到底是什么</h2>
  <p>Systematic Literature Review是一种具有严格方法论规范的文献研究方法。它不是简单地"系统地"读文献，而是用一套透明、可复制的流程来搜索、筛选和分析特定主题的所有相关文献。</p>
  <p>SLR的核心特征是：有明确的搜索策略（使用哪些数据库、什么关键词）、有清晰的筛选标准（哪些文献纳入、哪些排除、为什么）、整个过程是可复制的（另一个研究者按照你的方法应该得到相同的结果）。</p>

  <h2 id="vs">SLR vs 普通Literature Review</h2>
  <p><strong>目的不同：</strong>普通LR的目的是为你的研究提供理论背景和论证Gap的存在。SLR本身就是一种研究方法，它的目的是系统地回答一个具体的研究问题。</p>
  <p><strong>过程不同：</strong>普通LR可以灵活选择引用哪些文献。SLR必须遵循预定义的搜索和筛选协议（protocol），不能随意选择。</p>
  <p><strong>输出不同：</strong>普通LR是论文的一个章节。SLR可以是一整篇独立的研究论文。</p>
  <p><strong>工作量不同：</strong>一个合格的SLR通常需要筛选几百甚至上千篇文献，工作量远大于普通LR。</p>

  <div class="article-callout"><strong>常见误解</strong><br>"导师让我做Systematic Literature Review"不一定意味着要做严格的SLR。很多导师用这个词时，实际上指的是"系统地、全面地做文献综述"，而不是SLR这种独立的研究方法。如果不确定，一定要向导师确认。</div>

  <h2 id="when">什么时候该用SLR</h2>
  <p>SLR适合以下情况：你的整个研究目的就是回顾和综合某个领域的文献；你想量化某个领域的研究趋势（比如多少研究支持某个结论）；你的研究领域有大量但分散的实证研究需要汇总。</p>
  <p>SLR不适合以下情况：你只是需要为自己的实证研究提供理论背景；你的领域文献很少（SLR需要足够的文献量）；你的时间有限（硕士论文做SLR需要谨慎评估时间）。</p>

  <h2 id="steps">SLR的核心步骤</h2>
  <p><strong>第一步：制定Protocol。</strong>定义你的研究问题、搜索策略（数据库、关键词、时间范围）和筛选标准（纳入/排除标准）。Protocol应该在开始搜索前就确定好。</p>
  <p><strong>第二步：系统搜索。</strong>在选定的数据库中按照Protocol执行搜索。记录每个数据库的搜索结果数量。</p>
  <p><strong>第三步：筛选。</strong>按照预定义的标准，从标题/摘要筛选到全文筛选，逐步缩小文献范围。记录每一步排除了多少文献以及排除原因。通常用PRISMA流程图展示这个过程。</p>
  <p><strong>第四步：数据提取和分析。</strong>从最终纳入的文献中提取关键信息（作者、方法、主要发现等），并进行系统分析。</p>
  <p><strong>第五步：报告结果。</strong>按照PRISMA等报告指南撰写结果，确保过程透明、可复制。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["methodology不要乱选-选错研究方法整篇论文白写-硕士论文.html"] = '''<article class="article-content">
  <p class="article-lead">Methodology是论文中技术含量最高的部分之一。选错了研究方法，轻则需要重新收集数据，重则整篇论文的结论都站不住脚。本文帮你理解如何根据你的Research Question来选择最合适的研究方法。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#logic">方法选择的底层逻辑</a></li>
      <li><a href="#quant">什么时候用定量方法</a></li>
      <li><a href="#qual">什么时候用定性方法</a></li>
      <li><a href="#mixed">混合方法的正确打开方式</a></li>
      <li><a href="#common-mistakes">五个常见错误</a></li>
    </ol>
  </nav>

  <h2 id="logic">方法选择的底层逻辑</h2>
  <p>方法选择不是你的个人偏好，而是由你的Research Question决定的。你的RQ在问"多少"（how much/many）、"什么程度"（to what extent）还是"为什么"（why）、"怎样"（how）？前者通常指向定量方法，后者通常指向定性方法。</p>
  <p>这背后是两种不同的研究哲学（Research Philosophy）。定量方法基于实证主义（Positivism），假设存在可测量的客观现实。定性方法基于解释主义（Interpretivism），关注人们如何理解和建构意义。</p>

  <h2 id="quant">什么时候用定量方法</h2>
  <p>当你的RQ涉及变量之间的关系、差异的显著性或趋势的检验时，定量方法是首选。典型的定量RQ是："X对Y的影响程度如何？""A组和B组之间是否存在显著差异？"</p>
  <p>常用的定量方法包括：回归分析（研究变量间关系）、差异检验（比较不同组之间的差异）、问卷调查（大规模收集结构化数据）、面板数据分析（追踪时间序列数据）。</p>

  <h2 id="qual">什么时候用定性方法</h2>
  <p>当你的RQ需要深入理解某个现象的机制、过程或参与者的体验时，定性方法更合适。典型的定性RQ是："参与者如何体验X？""Y过程是怎样展开的？"</p>
  <p>常用的定性方法包括：半结构化访谈（深入了解个体经验）、案例研究（深度分析特定情境）、主题分析（从数据中发现模式）、焦点小组（探索群体观点）。</p>

  <div class="article-callout"><strong>不要掉入方法论陷阱</strong><br>有些同学选择方法的理由是"我擅长用Excel所以做定量"或"定性不用算数所以更简单"。这些都不是合理的选择依据。定性研究并不比定量简单，它对分析深度和批判性思维的要求甚至更高。</div>

  <h2 id="mixed">混合方法的正确打开方式</h2>
  <p>Mixed Methods看起来是"两全其美"，但实际上是对研究者要求最高的方法。你需要同时掌握定量和定性的技能，并且能够论证为什么需要两种方法的结合。</p>
  <p>混合方法适合的情况是：你需要先用定量方法发现模式，再用定性方法解释原因（解释型设计）；或者先用定性方法探索问题，再用定量方法验证发现（探索型设计）。</p>
  <p>如果你只是因为"不确定选哪个"而选了混合方法，这通常说明你对自己的RQ还不够清晰。先把RQ想清楚，方法自然就明确了。</p>

  <h2 id="common-mistakes">五个常见错误</h2>
  <p><strong>错误一：先选方法再定RQ。</strong>应该是RQ决定方法，而不是反过来。</p>
  <p><strong>错误二：用定量方法研究"为什么"。</strong>回归分析可以告诉你相关关系，但不能回答"为什么"这种因果机制的问题。</p>
  <p><strong>错误三：样本太小做定量。</strong>如果你的样本量只有30-50个，大多数统计检验的效力（statistical power）不够。</p>
  <p><strong>错误四：定性研究不够深入。</strong>只做了5个15分钟的访谈，这既不是合格的定性研究，也无法支撑有意义的结论。</p>
  <p><strong>错误五：方法描述太简略。</strong>Methodology不是告诉读者"我用了什么方法"就够了，还要解释为什么选这个方法、怎么保证数据质量、以及这个方法的局限是什么。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["导师让你做定量就做了-先看你的rq适不适合-methodology选择.html"] = '''<article class="article-content">
  <p class="article-lead">"导师建议做定量。"这是很多同学选择研究方法的全部理由。但导师的建议通常是基于你当时描述的选题方向给出的初步判断。如果你的Research Question后来发生了变化，或者导师对你的RQ理解有偏差，盲目做定量可能会让你走弯路。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#check">你的RQ适合定量吗：三个检查点</a></li>
      <li><a href="#data">数据可得性决定方法可行性</a></li>
      <li><a href="#discuss">如何与导师讨论方法选择</a></li>
      <li><a href="#switch">什么时候该考虑换方法</a></li>
    </ol>
  </nav>

  <h2 id="check">你的RQ适合定量吗：三个检查点</h2>
  <p><strong>检查点一：你的RQ是否可以用数字回答？</strong>如果你的RQ是"X和Y之间的关系是什么""X对Y的影响有多大"，这类问题可以用定量方法回答。但如果你的RQ是"人们如何理解X""X的过程是怎样的"，这类问题需要定性方法。</p>
  <p><strong>检查点二：你的变量能否被测量？</strong>定量研究需要明确的、可量化的变量。如果你研究的核心概念难以量化（比如"文化影响""权力关系"），强行量化可能会丢失最有意义的信息。</p>
  <p><strong>检查点三：你能获取足够的数据吗？</strong>定量研究通常需要较大的样本量。如果你的研究对象很特殊（比如"英国绿色债券发行的REITs"），可能找不到足够的数据点来进行有意义的统计分析。</p>

  <div class="article-callout"><strong>样本量参考</strong><br>对于回归分析，一般至少需要每个自变量对应10-15个观测值。如果你有5个自变量，至少需要50-75个数据点。如果达不到这个数字，你需要考虑减少变量或换用其他方法。</div>

  <h2 id="data">数据可得性决定方法可行性</h2>
  <p>很多看起来很好的定量研究方案，最终都卡在数据上。在确定方法之前，先回答以下问题：</p>
  <p>你的数据从哪里来？是公开数据库、商业数据库还是需要自己收集？获取这些数据需要多长时间、多少成本？数据的质量如何（缺失值多不多、是否有偏差）？</p>
  <p>如果你需要用问卷收集一手数据，要考虑：你能接触到足够多的受访者吗？回收率通常只有10-20%，你需要的有效问卷量要据此倒推。</p>

  <h2 id="discuss">如何与导师讨论方法选择</h2>
  <p>不要简单地问导师"我该用什么方法"。这个问题太开放，导师给出的也只能是一般性的建议。更好的做法是：</p>
  <p>带着你的具体情况去讨论："我的RQ是X，我打算用Y方法，数据来源是Z，预计样本量是N。您觉得这个方案可行吗？"这种具体的讨论才能得到有价值的反馈。</p>

  <h2 id="switch">什么时候该考虑换方法</h2>
  <p>如果你发现以下情况，可能需要重新考虑你的方法选择：数据收集进行了两个月但样本量远远不够；你的核心变量难以量化，只能用粗糙的代理变量；你发现已有的定量研究都没有得出有意义的结论，可能这个问题确实不适合用定量来研究。</p>
  <p>换方法不是失败。早发现问题早调整，比硬着头皮做完一个有缺陷的定量研究要好得多。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["理论框架不知道怎么选-三步帮你锁定theoretical-framework-论文写作.html"] = '''<article class="article-content">
  <p class="article-lead">Theoretical Framework是很多同学最头疼的部分。"我不知道用什么理论"是最常见的困惑。本文提供一个三步法，帮你从茫然中走出来，锁定一个适合你的研究的理论框架。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#what">理论框架到底是什么</a></li>
      <li><a href="#step1">第一步：从文献中找线索</a></li>
      <li><a href="#step2">第二步：筛选和匹配</a></li>
      <li><a href="#step3">第三步：构建你的框架</a></li>
    </ol>
  </nav>

  <h2 id="what">理论框架到底是什么</h2>
  <p>Theoretical Framework是你研究的"分析镜头"。它为你的研究提供一个解释机制，帮助你理解为什么你研究的现象会发生，以及你预期会观察到什么。</p>
  <p>打个比方：如果你的Research Question是"窗户外面发生了什么"，理论框架就是你选择戴哪副眼镜去看。同一个窗户，戴物理学家的眼镜你看到光学现象，戴社会学家的眼镜你看到人际互动。</p>

  <h2 id="step1">第一步：从文献中找线索</h2>
  <p>理论不是凭空想出来的。最好的来源是你已经读过的文献。在阅读Literature Review时，记录以下信息：每篇论文用了什么理论？哪些理论被反复使用？哪些理论被用在了与你相似的研究问题上？</p>
  <p>通常，你会发现你的领域中有3-5个常用理论。把它们列出来，了解每个理论的核心主张和适用条件。</p>

  <h2 id="step2">第二步：筛选和匹配</h2>
  <p>不是每个理论都适合你的研究。用以下标准筛选：</p>
  <p><strong>解释力：</strong>这个理论能否解释你研究的核心现象？如果你研究的是信息对市场行为的影响，Information Asymmetry Theory的解释力就比Maslow需求理论强。</p>
  <p><strong>可操作性：</strong>这个理论是否提供了可以检验的假设或可以观察的变量？纯哲学性的理论虽然有深度，但在实证研究中难以操作。</p>
  <p><strong>已有应用：</strong>这个理论在你的领域或相近领域是否已经有成功的应用案例？有前例意味着你可以借鉴他们的方法。</p>

  <div class="article-callout"><strong>常见理论推荐</strong><br>房地产金融常用理论：有效市场假说(EMH)、信号理论(Signalling Theory)、利益相关者理论(Stakeholder Theory)、制度理论(Institutional Theory)、委托代理理论(Agency Theory)、特征价格模型(Hedonic Pricing Model)。</div>

  <h2 id="step3">第三步：构建你的框架</h2>
  <p>选定理论后，你需要将它与你的具体研究问题对接。这一步的核心是：说清楚这个理论如何应用到你的研究情境中，以及它如何帮助你生成研究假设或分析框架。</p>
  <p>比如，如果你选择了利益相关者理论来研究ESG对REITs的影响，你需要说明：REITs面临哪些利益相关者的压力（投资者、租户、监管者）？这些压力如何通过ESG行为传导到财务表现？你预期的关系是什么？</p>
  <p>写作时，先用1-2段简明介绍理论的核心概念和起源，然后重点论述它如何应用到你的研究问题上。避免花太多篇幅介绍理论的一般知识，读者更关心的是你如何把理论用起来。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["理论框架不会写-改了上百篇论文的评分老师教你选理论-用理论-毕业论文.html"] = '''<article class="article-content">
  <p class="article-lead">作为改了上百篇论文的评分老师，我发现同学们在Theoretical Framework部分犯的最大错误不是选错了理论，而是不会"用"理论。很多人把理论框架写成了理论介绍，却没有说清楚理论和自己的研究有什么关系。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#role">理论框架在论文中的角色</a></li>
      <li><a href="#select">选理论的四个标准</a></li>
      <li><a href="#use">用理论的正确方式</a></li>
      <li><a href="#mistakes">评分老师最常见的批注</a></li>
    </ol>
  </nav>

  <h2 id="role">理论框架在论文中的角色</h2>
  <p>理论框架不是摆设。它在你的论文中承担三个具体功能：一是为你的研究提供解释机制（为什么你预期会观察到某种现象）；二是帮你生成研究假设（基于理论推导出可检验的命题）；三是指导你的分析框架（决定你关注哪些变量和关系）。</p>
  <p>如果你的理论框架只是"介绍了一个理论"，而没有在后续的假设提出、数据分析和讨论中被使用，那它就是多余的。评分老师在看论文时，会追踪你的理论是否贯穿全文。</p>

  <h2 id="select">选理论的四个标准</h2>
  <p><strong>标准一：解释力。</strong>这个理论能否解释你观察到的现象？选择能够回答"为什么"的理论，而不仅仅是描述"是什么"的理论。</p>
  <p><strong>标准二：已有先例。</strong>在你的领域或相近领域，是否有人用过这个理论？有先例意味着你可以借鉴他们的操作方式，降低出错风险。</p>
  <p><strong>标准三：可检验性。</strong>从这个理论出发，你能否推导出可以用你的数据检验的假设？如果不能，这个理论对你的研究没有实际帮助。</p>
  <p><strong>标准四：你能理解。</strong>不要为了显得高深而选一个你自己都不完全理解的理论。导师一眼就能看出你是否真正理解了你使用的理论。</p>

  <h2 id="use">用理论的正确方式</h2>
  <p>理论框架部分的写作应该遵循这个逻辑：</p>
  <p><strong>介绍理论（简短）：</strong>用1-2段介绍理论的核心概念、起源和主要观点。这部分要精炼，不要写成教科书。</p>
  <p><strong>连接研究（重点）：</strong>用2-3段说明这个理论如何应用到你的研究情境中。具体来说：理论中的哪些概念对应你研究中的哪些变量？理论预测了什么关系？这个预测如何转化为你的研究假设？</p>
  <p><strong>提出假设（成果）：</strong>基于理论推导，明确写出你的研究假设。每个假设都应该有理论依据。</p>

  <div class="article-callout"><strong>评分老师的真心话</strong><br>我们最怕看到的就是理论和分析"两张皮"。前面写了一大段理论，后面分析时完全没用上。如果你发现自己的分析部分不需要引用前面的理论框架就能独立成文，说明你的理论用得不对。</div>

  <h2 id="mistakes">评分老师最常见的批注</h2>
  <p><strong>"理论介绍太长，应用太少"：</strong>你花了三页介绍Agency Theory的起源和发展，却只用了一段说它和你的研究有什么关系。比例应该反过来。</p>
  <p><strong>"你为什么选这个理论？"：</strong>你没有论证为什么在众多可选理论中，这个理论最适合你的研究。需要加入方法论上的论证。</p>
  <p><strong>"理论和假设之间缺乏逻辑推导"：</strong>你的假设看起来是凭直觉提出的，而不是从理论逻辑中推导出来的。每个假设都需要有理论推导的过程。</p>
  <p><strong>"Discussion中没有回到理论"：</strong>在讨论结果时，你只是描述了发现了什么，没有用理论来解释为什么会有这样的发现。Discussion是你展示理论理解力的关键部分。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["理论框架怎么用进analysis-别让它成为摆设-论文数据分析.html"] = '''<article class="article-content">
  <p class="article-lead">很多同学在Literature Review中写了理论框架，到了Analysis和Discussion部分却完全忘记了它的存在。理论框架不能只是Proposal和LR中的装饰品，它必须贯穿到你的分析和讨论中。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#why">为什么理论必须用进Analysis</a></li>
      <li><a href="#how-quant">定量研究中如何用理论</a></li>
      <li><a href="#how-qual">定性研究中如何用理论</a></li>
      <li><a href="#discussion">Discussion中的理论对话</a></li>
    </ol>
  </nav>

  <h2 id="why">为什么理论必须用进Analysis</h2>
  <p>理论框架是你的分析"透镜"。没有理论的分析只是在描述数据，有理论的分析才是在解释现象。区别就像看体检报告：没学过医学的人只能说"这个数值高了"，医生能告诉你"这说明什么、为什么、以及接下来会怎样"。</p>
  <p>从评分标准来看，大多数英国大学的Assessment Criteria都明确要求"理论应用"（application of theory）。如果理论只出现在LR中而没有贯穿到分析，你在这个维度上的得分会很低。</p>

  <h2 id="how-quant">定量研究中如何用理论</h2>
  <p><strong>假设推导阶段：</strong>你的每个研究假设都应该从理论出发。比如，基于信号理论，你可以预期ESG评分较高的REITs应该有更低的信息不对称，从而带来更高的估值溢价。</p>
  <p><strong>变量选择阶段：</strong>理论帮你决定纳入哪些变量和控制变量。你选择的每个变量都应该在理论框架中有其位置。</p>
  <p><strong>结果解释阶段：</strong>当你报告回归结果时，不要只说"系数显著"。要用理论来解释为什么这个结果是合理的（或者如果不显著，为什么理论预测可能在这个情境中不成立）。</p>

  <h2 id="how-qual">定性研究中如何用理论</h2>
  <p><strong>编码框架：</strong>理论可以为你的主题分析提供先验编码（deductive codes）。比如，如果你使用利益相关者理论分析访谈数据，你可以预先设定利益相关者类型作为编码类别。</p>
  <p><strong>主题组织：</strong>用理论来组织你的分析章节。每个主要发现可以对应理论框架中的一个概念或命题。</p>
  <p><strong>深度解释：</strong>在描述受访者的观点后，用理论来解释为什么他们会有这样的看法或行为。</p>

  <div class="article-callout"><strong>理论应用的信号词</strong><br>在Analysis和Discussion中，这些句式表明你在使用理论："This finding is consistent with [Theory]'s prediction that..."；"[Theory] would explain this result as..."；"Contrary to [Theory]'s expectation, the data shows..."。</div>

  <h2 id="discussion">Discussion中的理论对话</h2>
  <p>Discussion是你与理论"对话"的关键部分。这个对话有三个层次：</p>
  <p><strong>层次一：验证。</strong>你的发现是否支持理论的预测？如果支持，说明在什么条件下理论是适用的。</p>
  <p><strong>层次二：修正。</strong>你的发现是否揭示了理论在你的研究情境中的局限性？也许理论在大方向上是对的，但需要加入特定的调节条件。</p>
  <p><strong>层次三：扩展。</strong>你的发现是否为理论增加了新的维度或应用场景？这就是你的理论贡献所在。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["discussion不是重复results-90-的人都写错了-论文写作.html"] = '''<article class="article-content">
  <p class="article-lead">Discussion是论文中最容易写错的部分。最常见的错误就是把Discussion写成了Results的重复版，只是换了种说法把数据结果再描述一遍。真正的Discussion应该做的是解释、比较和理论对话。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#difference">Results和Discussion的本质区别</a></li>
      <li><a href="#what-to-do">Discussion应该做的四件事</a></li>
      <li><a href="#structure">Discussion的写作结构</a></li>
      <li><a href="#avoid">要避免的常见问题</a></li>
    </ol>
  </nav>

  <h2 id="difference">Results和Discussion的本质区别</h2>
  <p>Results回答的是"你发现了什么"（what）。Discussion回答的是"这意味着什么"（so what）和"为什么"（why）。</p>
  <p>Results是客观描述：表格中的数据、统计检验的结果、访谈中的主题。Discussion是主观分析：这些发现说明了什么？为什么会出现这样的结果？这些结果与现有文献和理论有什么关系？</p>

  <h2 id="what-to-do">Discussion应该做的四件事</h2>
  <p><strong>第一：解释结果。</strong>不是重述结果，而是解释结果背后的原因。为什么ESG评分高的REITs股价表现更好？是因为信息透明度提高了？还是因为吸引了ESG基金的资金流入？</p>
  <p><strong>第二：与文献对话。</strong>你的发现与前人研究是一致还是矛盾？如果一致，这增强了什么理论的解释力？如果矛盾，可能的原因是什么？</p>
  <p><strong>第三：回到理论框架。</strong>你的发现是否支持你在LR中提出的理论预测？是否需要修正或扩展这个理论？</p>
  <p><strong>第四：讨论实际意义。</strong>你的发现对实践有什么启示？对政策制定者、投资者或行业从业者有什么建议？</p>

  <div class="article-callout"><strong>写作技巧</strong><br>Discussion的每一段应该遵循这个结构：先简要提及一个关键发现（一句话即可），然后花大部分篇幅解释、比较和讨论这个发现。如果你发现每段的大部分内容都在描述数据，那你还是在写Results。</div>

  <h2 id="structure">Discussion的写作结构</h2>
  <p>推荐以下结构：</p>
  <p><strong>开篇：</strong>用1-2段总结你的核心发现，说明你的研究回答了什么问题。</p>
  <p><strong>主体：</strong>按照你的Research Questions或假设逐一讨论。每个RQ/假设用2-3段展开讨论，包括解释、文献对比和理论分析。</p>
  <p><strong>收尾：</strong>讨论你发现的实践意义和理论贡献，然后过渡到Conclusion。</p>

  <h2 id="avoid">要避免的常见问题</h2>
  <p><strong>问题一：引入新数据。</strong>Discussion中不应该出现Results部分没有提到的新数据或新分析。如果你在Discussion中才发现需要补充分析，把它加到Results中。</p>
  <p><strong>问题二：过度推断。</strong>不要从你的数据中推导出数据无法支持的结论。如果你发现的是相关关系，不要在Discussion中说成因果关系。</p>
  <p><strong>问题三：忽视不显著的结果。</strong>统计不显著的结果也值得讨论。为什么你预期的关系没有出现？这可能比显著的结果更有趣。</p>
  <p><strong>问题四：太短或太长。</strong>Discussion应该是论文中最有深度的部分之一。太短说明你的分析不够深入，太长可能是因为你在重复Results的内容。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

def main():
    content_dir = Path("content")
    content_dir.mkdir(exist_ok=True)

    for filename, content in ARTICLES.items():
        content_file = content_dir / filename
        content_file.write_text(content, encoding="utf-8")

        video_file = Path("videos") / filename
        if video_file.exists():
            result = subprocess.run(
                ["python3", "scripts/convert_video_page.py", str(video_file), str(content_file)],
                capture_output=True, text=True
            )
            print(result.stdout.strip())
            if result.returncode != 0:
                print(f"  ERROR: {result.stderr.strip()}")
        else:
            print(f"NOT FOUND: {video_file}")

if __name__ == "__main__":
    main()
