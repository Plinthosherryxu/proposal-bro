#!/usr/bin/env python3
"""Batch 3: Generate article content for pages 21-30 (Feedback, Tools & Applications)."""
import subprocess, os, pathlib

CONTENT_DIR = pathlib.Path("content")
CONVERT_SCRIPT = "scripts/convert_video_page.py"

ARTICLES = {
    # 21
    "导师的5句潜台词-你真的听懂了吗-留学生论文反馈.html": """<article class="article-content">
<p class="article-lead">导师给你论文反馈时，说的每一句话背后，往往藏着你没听出来的真实意思。这不是因为导师故意为难你——而是学术语境下的表达方式，和日常沟通完全不同。读懂这些"潜台词"，能帮你少走很多弯路。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">"你需要更多evidence"</a></li>
<li><a href="#s2">"这段太descriptive了"</a></li>
<li><a href="#s3">"你的研究不够focused"</a></li>
<li><a href="#s4">"你需要be more critical"</a></li>
<li><a href="#s5">"这里needs more work"</a></li>
<li><a href="#s6">如何回应导师反馈</a></li>
</ol>
</nav>

<h2 id="s1">"你需要更多evidence"——不是让你多引用</h2>
<p>很多同学一听到这句话，就开始疯狂堆文献。但导师真正想说的是：你的论点缺乏支撑，逻辑链不完整。</p>
<p>你可能写了一个观点，但没有解释这个观点是怎么从数据或文献中推导出来的。导师需要看到的是"因为A（数据/文献），所以B（你的观点）"这样的推理过程。</p>
<div class="article-callout"><strong>怎么改？</strong><br>回到每一个论点，检查它后面是否有具体的数据引用或文献支撑。如果只是"根据Smith (2020)，XX很重要"，那就是在陈述文献，而不是用文献来论证你的观点。</div>

<h2 id="s2">"这段太descriptive了"——不是嫌你写多了</h2>
<p>Descriptive是英国大学评分标准里最常见的扣分词之一。导师不是说你不该描述，而是说你只在描述，没有分析。</p>
<p>描述是告诉读者"是什么"，分析是告诉读者"为什么"和"意味着什么"。如果你整段都在复述文献说了什么，而没有评价这些发现的意义、局限性或与你研究的关联，那就是descriptive。</p>
<h3>改前 vs 改后</h3>
<p><strong>改前（descriptive）：</strong>"Smith (2020)研究了远程办公对生产力的影响，发现生产力提高了15%。Jones (2021)也发现类似结果。"</p>
<p><strong>改后（analytical）：</strong>"虽然Smith (2020)和Jones (2021)都报告了远程办公带来的生产力提升，但两项研究均基于自我报告数据，这可能导致对实际效果的高估。此外，两项研究都没有控制行业差异这一变量，因此其结论在制造业等需要现场协作的领域中是否成立，仍需进一步验证。"</p>

<h2 id="s3">"你的研究不够focused"——不是让你删内容</h2>
<p>当导师说research不够focused时，真正的问题通常是：你试图在一篇论文里回答太多问题，或者你的研究问题（Research Question）本身太宽泛。</p>
<p>一篇硕士论文通常只能深入回答一到两个明确的研究问题。如果你的RQ是"探索X对Y的影响"，而X和Y都是很大的概念，那你的研究就很难在有限篇幅里做到深入。</p>
<div class="article-callout"><strong>怎么改？</strong><br>用"谁、在哪里、什么时候、怎样"这些限定词来缩小你的RQ。比如把"远程办公对员工的影响"缩小为"2020年后英国科技行业中层管理者对混合办公模式的工作满意度感知"。</div>

<h2 id="s4">"你需要be more critical"——不是让你批评别人</h2>
<p>Critical thinking在学术写作中不是"批评"，而是"有判断力的分析"。导师希望你不要全盘接受文献的观点，而是能够评估每项研究的方法是否可靠、结论是否有局限、在你的研究背景下是否适用。</p>
<p>具体来说，critical的写法包括：指出研究的方法论局限（样本量小、时间跨度短）、比较不同研究的矛盾之处、评估理论在不同context下的适用性。</p>
<h3>批判性写法示范</h3>
<p>不是说"Smith的研究不好"，而是："Smith (2020)的发现虽然在小规模定性研究中具有说服力，但由于样本仅限于伦敦金融城的从业者，其结论能否推广到其他城市和行业背景，还需要进一步验证。"</p>

<h2 id="s5">"这里needs more work"——不是在敷衍你</h2>
<p>这句话看起来最模糊，但其实导师是在给你一个信号：这个部分存在结构性问题，不是修修补补能解决的。</p>
<p>通常"needs more work"意味着这个章节的逻辑框架有问题——可能是段落之间缺乏过渡、论证顺序不合理，或者整个section的核心论点不清晰。</p>
<div class="article-callout"><strong>怎么改？</strong><br>先把这个section的每个段落的主旨句（topic sentence）提取出来，看看它们连起来是否构成一条清晰的论证线。如果连不起来，说明你需要重新组织这个部分的结构，而不仅仅是修改措辞。</div>

<h2 id="s6">如何正确回应导师反馈</h2>
<p>收到反馈后，不要急着改。先花时间理解导师真正想要什么。可以把反馈分为三类：</p>
<ul>
<li><strong>方向性反馈：</strong>影响论文整体走向的建议，优先处理</li>
<li><strong>结构性反馈：</strong>关于章节组织和逻辑的建议，其次处理</li>
<li><strong>细节性反馈：</strong>关于引用、格式、措辞的建议，最后处理</li>
</ul>
<p>如果不确定导师的意思，最好的方式是在下次meeting时准备一个具体的修改方案让导师确认，而不是简单地问"请问这里该怎么改"。</p>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 22
    "读懂导师的反馈-论文指导中的潜台词-论文lab.html": """<article class="article-content">
<p class="article-lead">每次收到导师的反馈邮件，你是不是也有这种感觉："每个字都认识，连起来就不知道该怎么改了"？导师的反馈往往简短、含蓄，但背后都有非常明确的指向。这篇文章帮你翻译五种最常见的导师反馈。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">为什么导师的反馈这么"模糊"</a></li>
<li><a href="#s2">五种常见反馈的真实含义</a></li>
<li><a href="#s3">读反馈的正确步骤</a></li>
<li><a href="#s4">如何在meeting中有效沟通</a></li>
</ol>
</nav>

<h2 id="s1">为什么导师的反馈这么"模糊"</h2>
<p>首先要理解一个前提：导师不是不想写清楚，而是他们在用学术圈的"行话"和你交流。这些表达在学术写作中有非常固定的含义，只是你还没有习惯这套语境。</p>
<p>另外，导师通常希望你自己去思考解决方案，而不是直接告诉你答案。这是学术训练的一部分——培养你独立分析和解决问题的能力。</p>

<h2 id="s2">五种常见反馈的真实含义</h2>
<h3>1. "This is interesting, but..."</h3>
<p>"But"后面才是重点。导师通常不会直接否定你的想法，而是用"interesting"作为缓冲，然后给出真正的问题所在。关注but后面的内容，那才是你需要改的方向。</p>

<h3>2. "I'm not sure this is relevant"</h3>
<p>这不是说你写的内容不好，而是说它偏离了你的研究问题。检查一下这段内容和你的RQ之间的关联——如果需要超过两句话来解释为什么它relevant，那它可能真的不属于这里。</p>

<h3>3. "Can you unpack this?"</h3>
<p>你把一个复杂的观点压缩成了一句话，导师觉得这里需要更多的解释和论证。把这句话展开成一个完整的段落：先解释概念，再给出证据，最后说明意义。</p>

<h3>4. "What's your argument here?"</h3>
<p>这是一个严肃的信号——导师找不到你在这个section要论证什么。回到你的核心论点，确保每个段落都在围绕一个明确的argument展开。</p>

<h3>5. "Consider the implications"</h3>
<p>你呈现了发现但没有讨论它意味着什么。想一想：这个发现对理论有什么贡献？对实践有什么建议？对未来研究有什么启示？</p>

<div class="article-callout"><strong>记住一个原则</strong><br>导师的反馈越短，问题往往越大。一句"This needs more work"可能意味着整个section需要重写，而两页详细的批注反而说明你的框架是对的，只需要细节调整。</div>

<h2 id="s3">读反馈的正确步骤</h2>
<p>不要收到反馈就立刻开始改。建议你按照以下步骤处理：</p>
<ol>
<li><strong>通读一遍：</strong>不做任何修改，先整体理解导师的意思</li>
<li><strong>分类标记：</strong>哪些是方向性的，哪些是结构性的，哪些是措辞细节</li>
<li><strong>排优先级：</strong>先处理影响全局的反馈，再处理局部问题</li>
<li><strong>制定修改计划：</strong>写下你打算怎么改，如果不确定就带到下次meeting</li>
</ol>

<h2 id="s4">如何在meeting中有效沟通</h2>
<p>很多同学在meeting中不敢追问，怕显得自己不行。但其实导师最欣赏的是能够主动思考、准备好问题来讨论的学生。</p>
<p>好的做法是提前把你的理解和修改方案写下来，meeting时说："我理解您的反馈是希望我做XX，我的修改方案是YY，您觉得这个方向对吗？"这比"请问这里该怎么改"有效一百倍。</p>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 23
    "导师说-be-more-critical-到底是什么意思-论文lab.html": """<article class="article-content">
<p class="article-lead">"Be more critical"大概是留学生论文反馈里出现频率最高的一句话。但critical在学术写作中，不是"批评"的意思——它指的是一种有判断力的、基于证据的分析方式。搞清楚这个概念，你的论文写作会提升一个档次。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">Critical ≠ 批评</a></li>
<li><a href="#s2">Critical Writing的四个层次</a></li>
<li><a href="#s3">改前 vs 改后对比</a></li>
<li><a href="#s4">如何在每个章节展现批判性</a></li>
</ol>
</nav>

<h2 id="s1">Critical ≠ 批评</h2>
<p>很多同学一听到"be more critical"，就开始在论文里写"Smith的研究有很多问题"或者"这个理论已经过时了"。这不是批判性思维——这是没有根据的否定。</p>
<p>学术批判性（critical analysis）的核心是：基于明确的标准，对现有研究进行有理有据的评估。你不需要攻击任何人，你需要做的是展示你的独立思考。</p>
<div class="article-callout"><strong>批判性的三个要素</strong><br>1. 评估（evaluate）：这项研究的方法是否适合它要回答的问题？<br>2. 比较（compare）：不同研究之间有什么一致或矛盾之处？<br>3. 判断（judge）：在你的研究语境下，哪些发现最相关、最可靠？</div>

<h2 id="s2">Critical Writing的四个层次</h2>
<h3>第一层：描述（Description）</h3>
<p>"Smith (2020)研究了X，发现了Y。" ——这是纯描述，没有任何分析。</p>

<h3>第二层：总结归纳（Summary）</h3>
<p>"多项研究都发现远程办公提高了生产力。" ——比描述好一点，但仍然没有你自己的分析。</p>

<h3>第三层：评价分析（Analysis）</h3>
<p>"虽然Smith (2020)报告了15%的生产力提升，但该研究样本仅包含IT行业员工，且使用自我报告量表，这可能影响结果的可推广性。" ——这才开始有批判性。</p>

<h3>第四层：综合判断（Synthesis）</h3>
<p>"综合Smith (2020)和Jones (2021)的发现，远程办公对生产力的影响可能因行业、岗位类型和组织文化而异。这种差异性恰好为本研究提供了切入点：在高校行政管理这一尚未充分研究的领域中，探索远程办公的实际效果。" ——这是最高层次的批判性写作。</p>

<h2 id="s3">改前 vs 改后对比</h2>
<p><strong>改前：</strong>"Sustainable development is very important. Many scholars have studied this topic. Smith (2020) found that green buildings save energy. Jones (2021) also confirmed this."</p>
<p><strong>改后：</strong>"While the energy-saving benefits of green buildings are well-documented (Smith, 2020; Jones, 2021), both studies relied on data from newly constructed commercial buildings in temperate climates, raising questions about whether similar savings can be achieved in retrofit projects or in regions with more extreme weather conditions. This gap is particularly significant given that over 80% of the UK's existing building stock will still be in use by 2050 (CCC, 2019)."</p>

<h2 id="s4">如何在每个章节展现批判性</h2>
<ul>
<li><strong>Literature Review：</strong>不要逐篇总结文献，而是按主题组织，比较不同观点，指出研究空白</li>
<li><strong>Methodology：</strong>解释为什么你选择这种方法，承认它的局限性，说明你如何应对</li>
<li><strong>Discussion：</strong>把你的发现和现有文献对话——哪些一致？哪些矛盾？为什么？</li>
<li><strong>Conclusion：</strong>诚实地讨论你的研究的局限性和未来研究方向</li>
</ul>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 24
    "实证不显著怎么办-评分老师教你三步写出高分discussion-英国毕业论文.html": """<article class="article-content">
<p class="article-lead">数据分析完了，结果跟你预期的不一样——有的假设没有得到支持，有的结果不显著。这是大多数同学在写Discussion章节时最慌的时刻。但作为多年评分经验的老师告诉你：不显著的结果不会让你挂科，不会讨论才会。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">不显著不等于失败</a></li>
<li><a href="#s2">第一步：回到你的Research Question</a></li>
<li><a href="#s3">第二步：和已有文献对话</a></li>
<li><a href="#s4">第三步：解释可能的原因</a></li>
<li><a href="#s5">Discussion的常见错误</a></li>
</ol>
</nav>

<h2 id="s1">不显著不等于失败</h2>
<p>很多同学觉得实证结果不显著就意味着论文写不下去了。这是对学术研究最大的误解之一。</p>
<p>在学术界，null result（无效结果）同样有价值。它告诉我们某种假设的关系可能不存在，或者在特定条件下不成立。很多顶级期刊都会发表不显著结果的论文，只要Discussion部分写得好。</p>
<div class="article-callout"><strong>评分老师看什么？</strong><br>评分老师不看你的结果是否"好看"，而是看你能否围绕你的结果展开有深度的学术讨论。一篇结果显著但Discussion只是重复Results的论文，分数不会高。反之，一篇结果不显著但讨论深入的论文，完全可以拿到distinction。</div>

<h2 id="s2">第一步：回到你的Research Question</h2>
<p>Discussion的第一段不是重复数据，而是直接回答你的研究问题。用明确的语言说：你的数据是否支持你的假设？如果支持，程度如何？如果不支持，这意味着什么？</p>
<p>例如："The findings suggest that the relationship between X and Y is not as straightforward as hypothesised. While H1 was supported by the data, H2 and H3 were not, indicating that..."</p>

<h2 id="s3">第二步：和已有文献对话</h2>
<p>这是Discussion最核心的部分。你需要把你的结果放到已有研究的脉络中去讨论：</p>
<ul>
<li><strong>如果和前人研究一致：</strong>说明你的发现在什么方面支持了现有理论，你的研究在什么层面上增强了证据基础</li>
<li><strong>如果和前人研究矛盾：</strong>这正是Discussion最有价值的地方。思考为什么会有差异——样本不同？方法不同？文化背景不同？时间跨度不同？</li>
</ul>

<h2 id="s4">第三步：解释可能的原因</h2>
<p>当结果不显著时，你需要提出合理的解释。这些解释可以从以下几个角度入手：</p>
<ol>
<li><strong>样本：</strong>样本量是否足够？样本是否具有代表性？</li>
<li><strong>测量工具：</strong>你使用的问卷或量表是否能准确捕捉你想测量的概念？</li>
<li><strong>研究设计：</strong>横截面数据能否捕捉到时间维度上的变化？</li>
<li><strong>理论假设：</strong>是否有未考虑的中介变量或调节变量？</li>
<li><strong>外部因素：</strong>数据收集期间是否有特殊事件影响了结果（如疫情）？</li>
</ol>

<h2 id="s5">Discussion的常见错误</h2>
<p><strong>错误一：重复Results。</strong>Discussion不是用文字重新描述你的图表。读者已经看过你的Results了，他们在Discussion中要看到的是解读和洞察。</p>
<p><strong>错误二：过度推断。</strong>不要从不显著的结果中得出"X和Y之间没有关系"这样的绝对结论。正确的说法是"在本研究的条件下，未发现X和Y之间的显著关系"。</p>
<p><strong>错误三：忽视局限性。</strong>每项研究都有局限。诚实地讨论局限性不会降低你的分数——试图掩盖才会。</p>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 25
    "数据分析结果怎么呈现-表格-图表-文字的正确搭配-论文findings.html": """<article class="article-content">
<p class="article-lead">很多同学写Findings/Results章节时犯两个极端：要么把SPSS截图直接粘贴进去，要么全用文字描述数据。这两种都不对。好的数据呈现是表格、图表和文字的有机配合，让读者快速抓住关键发现。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">为什么SPSS截图是大忌</a></li>
<li><a href="#s2">定量Results的标准结构</a></li>
<li><a href="#s3">表格 vs 图表：什么时候用什么</a></li>
<li><a href="#s4">文字描述的正确写法</a></li>
<li><a href="#s5">定性数据的呈现方式</a></li>
</ol>
</nav>

<h2 id="s1">为什么SPSS截图是大忌</h2>
<p>在学术论文中直接使用统计软件的截图是不专业的做法，原因有三：</p>
<ul>
<li><strong>格式不规范：</strong>SPSS输出的表格不符合APA或任何学术出版标准</li>
<li><strong>信息冗余：</strong>软件输出包含大量读者不需要的统计量</li>
<li><strong>缺乏选择性：</strong>直接截图说明你没有思考哪些信息是关键的</li>
</ul>
<div class="article-callout"><strong>正确的做法</strong><br>从SPSS输出中提取关键数据，自己制作规范的表格。只呈现与你的研究问题直接相关的统计量。这个过程本身就是你分析能力的体现。</div>

<h2 id="s2">定量Results的标准结构</h2>
<p>一份规范的定量Results章节通常包含四个部分：</p>
<ol>
<li><strong>样本描述（Descriptive Statistics）：</strong>样本的基本特征，如年龄、性别分布，用一张demographics表呈现</li>
<li><strong>信效度检验：</strong>Cronbach's alpha值、因子分析结果，证明你的测量工具是可靠的</li>
<li><strong>变量描述与相关分析：</strong>各变量的均值、标准差和相关系数矩阵</li>
<li><strong>假设检验结果：</strong>回归分析、t检验或方差分析的核心结果</li>
</ol>
<p>每个部分先用文字概述关键发现，再用表格或图表提供详细数据。</p>

<h2 id="s3">表格 vs 图表：什么时候用什么</h2>
<p><strong>用表格：</strong>当你需要呈现精确数值时，比如回归系数、p值、均值比较。读者需要查看具体数字来评估你的结果。</p>
<p><strong>用图表：</strong>当你需要展示趋势、比较或分布时。折线图适合时间趋势，柱状图适合组间比较，散点图适合变量关系。</p>
<p><strong>关键原则：</strong>同样的数据不要既用表格又用图表。选择最能帮助读者理解的那一种。</p>

<h2 id="s4">文字描述的正确写法</h2>
<p>Results章节的文字不是复述表格里的每一个数字，而是引导读者关注最重要的发现。</p>
<p><strong>好的写法：</strong>"Multiple regression analysis revealed that organizational culture was the strongest predictor of employee satisfaction (β = .42, p &lt; .001), accounting for 18% of the variance (see Table 4.3)."</p>
<p><strong>不好的写法：</strong>"Table 4.3 shows that the beta for organizational culture is .42, the beta for leadership style is .28, the beta for compensation is .15..."（逐一列举所有数字）</p>

<h2 id="s5">定性数据的呈现方式</h2>
<p>如果你做的是定性研究，数据呈现同样需要结构化：</p>
<ul>
<li><strong>先呈现主题（themes），</strong>然后用直接引用（direct quotes）来支撑每个主题</li>
<li><strong>引用要有选择性：</strong>选最能代表该主题的一到两条引用，不是把所有相关内容都贴上</li>
<li><strong>主题之间要有逻辑关系：</strong>它们是并列的还是层层递进的？可以用thematic map来可视化</li>
</ul>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 26
    "套磁邮件怎么写-phd申请必备的邮件模板和技巧-博士申请.html": """<article class="article-content">
<p class="article-lead">套磁（cold email to a potential supervisor）是PhD申请中最重要、也是最容易搞砸的一步。一封好的套磁邮件能让教授对你产生兴趣，主动帮你推进申请；而一封模板化的邮件只会被直接忽略。这篇文章教你写出让教授愿意回复的邮件。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">套磁邮件的核心逻辑</a></li>
<li><a href="#s2">四段式结构</a></li>
<li><a href="#s3">每段怎么写</a></li>
<li><a href="#s4">篇幅和格式</a></li>
<li><a href="#s5">常见错误</a></li>
</ol>
</nav>

<h2 id="s1">套磁邮件的核心逻辑</h2>
<p>教授收到的套磁邮件非常多，大部分一眼就能看出是群发的模板。让你脱颖而出的关键是：展示你真的了解这个教授的研究，并且你的兴趣和能力与他们的方向高度匹配。</p>
<p>套磁不是求职信，不是简历摘要，更不是表忠心。它的本质是一次学术交流的开端——你在告诉教授："我认真研究过你的工作，我有能力和你一起推进这个方向。"</p>

<h2 id="s2">四段式结构</h2>
<div class="article-callout"><strong>标准四段结构</strong><br>第一段：为什么联系这位教授（具体到某篇论文或某个项目）<br>第二段：你的研究背景和兴趣<br>第三段：你想做什么、初步的研究想法<br>第四段：礼貌收尾、附上CV</div>

<h2 id="s3">每段怎么写</h2>
<h3>第一段：展示你做了功课</h3>
<p>不要写"I am very interested in your research area"。要具体到某一篇论文或某个项目。例如："I read your recent paper on [具体论文题目] published in [期刊名], and I found your approach to [具体方法或发现] particularly insightful, especially the finding that..."</p>
<p>这段话的目的是让教授在前三秒就知道你不是在群发，你真的读过他们的论文。</p>

<h3>第二段：建立你的可信度</h3>
<p>简明扼要地介绍你的学术背景、研究经验和相关技能。重点是与教授研究方向相关的经验。如果你发表过论文，提一下；如果做过相关的研究助理工作，提一下；如果有定量或定性分析的技能，提一下。</p>

<h3>第三段：展示你的思考</h3>
<p>这段是加分项。用两到三句话描述你对未来研究的初步想法——不需要是完整的proposal，但要让教授看到你有独立思考的能力。这个想法最好能和教授的研究方向产生连接。</p>

<h3>第四段：简洁收尾</h3>
<p>表达希望进一步交流的意愿，附上CV，不要太长。"I would welcome the opportunity to discuss potential research directions. I have attached my CV for your reference."</p>

<h2 id="s4">篇幅和格式</h2>
<p>整封邮件控制在250-300个英文单词。教授没有时间看长篇大论。邮件标题写清楚你的来意，例如："Prospective PhD Student – [你的研究方向关键词]"</p>
<p>发送时间建议选择教授所在时区的工作日上午。如果一周后没有回复，可以发一封简短的follow-up。超过两封没回复就不要再发了。</p>

<h2 id="s5">常见错误</h2>
<ul>
<li><strong>群发模板：</strong>教授名字都没改就发出去，或者内容太泛泛，一看就是群发</li>
<li><strong>过度谦卑：</strong>"I know I'm not qualified, but..."——这种开头直接劝退</li>
<li><strong>附件太多：</strong>第一封邮件只附CV就够了，不要附论文、成绩单、推荐信</li>
<li><strong>研究方向不匹配：</strong>教授做城市交通，你写你想研究金融市场——这封邮件注定没有回复</li>
</ul>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 27
    "学术cv怎么写-招生老师教你从做了什么到理解了什么-硕博申请.html": """<article class="article-content">
<p class="article-lead">学术CV不是简历。很多同学把求职用的简历改改就拿来申请硕博，结果第一轮就被筛掉了。作为招生端的参与者，我可以告诉你：教授花在每份CV上的时间大约30秒。在这30秒里，你需要让他们看到的不是你"做了什么"，而是你"理解了什么"。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">学术CV和求职简历的区别</a></li>
<li><a href="#s2">必须包含的核心模块</a></li>
<li><a href="#s3">研究经验怎么写</a></li>
<li><a href="#s4">没有发表怎么办</a></li>
<li><a href="#s5">格式注意事项</a></li>
</ol>
</nav>

<h2 id="s1">学术CV和求职简历的区别</h2>
<p>求职简历强调的是成果和业绩——"我负责了XX项目，增长了YY%"。学术CV强调的是研究能力和学术潜力——你有没有提出好问题的能力，有没有独立研究的经验，有没有在学术环境中产出的能力。</p>
<p>所以学术CV不看你在实习中管了多少人，而看你在研究中学会了什么方法、解决了什么问题、产出了什么成果。</p>

<h2 id="s2">必须包含的核心模块</h2>
<ol>
<li><strong>Education：</strong>学历、学校、专业、GPA（如果不错的话）、相关课程</li>
<li><strong>Research Experience：</strong>最重要的部分——项目名称、你的角色、使用的方法、主要发现</li>
<li><strong>Publications / Conference Presentations：</strong>如果有的话</li>
<li><strong>Skills：</strong>研究方法技能（定量：SPSS、R、Python；定性：NVivo、访谈编码）</li>
<li><strong>Awards / Scholarships：</strong>学术相关的奖项</li>
<li><strong>References：</strong>两到三位推荐人的联系方式</li>
</ol>
<div class="article-callout"><strong>不需要放什么？</strong><br>照片、出生日期、婚姻状况、兴趣爱好、与学术无关的工作经验（除非它为你的研究方向提供了行业背景）。</div>

<h2 id="s3">研究经验怎么写</h2>
<p>这是整份CV中最有区分度的部分。不要只写"参与了XX教授的研究项目"，而要写：</p>
<ul>
<li>你在项目中<strong>具体做了什么</strong>（设计问卷、收集数据、文献检索、数据分析）</li>
<li>你使用了<strong>什么方法</strong>（半结构化访谈、回归分析、主题分析）</li>
<li>你<strong>学到了什么</strong>或<strong>发现了什么</strong>（如果有具体成果的话）</li>
</ul>
<p>例如："Conducted 15 semi-structured interviews with property managers across Greater Manchester, employed thematic analysis using NVivo to identify three key themes related to ESG adoption barriers in the UK commercial property sector."</p>

<h2 id="s4">没有发表怎么办</h2>
<p>很多硕士申请者甚至部分博士申请者都没有正式发表。这完全正常。你可以用以下方式弥补：</p>
<ul>
<li><strong>本科论文/硕士论文：</strong>写上题目、指导教授、简要方法和发现</li>
<li><strong>课程论文中的研究性作业：</strong>如果做了独立的小型研究</li>
<li><strong>学术会议poster或presentation：</strong>即使是校内的</li>
<li><strong>正在进行的研究（Works in Progress）：</strong>列出来，标注"in preparation"</li>
</ul>

<h2 id="s5">格式注意事项</h2>
<p>学术CV没有页数限制（和一页简历不同），但硕士申请者通常两到三页就够了。使用简洁的格式，不要花哨的设计。内容按时间倒序排列（最新的在前）。确保联系信息准确、推荐人已经事先同意被列为推荐人。</p>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 28
    "msc-dissertation-proposal怎么写-ai辅助工具实操演示-硕士论文.html": """<article class="article-content">
<p class="article-lead">MSc Dissertation Proposal是硕士论文的起点——它不是一份简单的计划书，而是你向导师和评审委员会证明你的研究是可行的、有价值的关键文件。这篇文章结合AI辅助工具的实操演示，手把手教你写出一份扎实的Proposal。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">MSc Proposal的六个核心组成部分</a></li>
<li><a href="#s2">选题与Research Question</a></li>
<li><a href="#s3">Literature Review怎么写</a></li>
<li><a href="#s4">Methodology部分</a></li>
<li><a href="#s5">AI工具如何辅助写作</a></li>
<li><a href="#s6">常见被打回的原因</a></li>
</ol>
</nav>

<h2 id="s1">MSc Proposal的六个核心组成部分</h2>
<ol>
<li><strong>Title：</strong>清晰、具体、包含关键变量和研究范围</li>
<li><strong>Introduction & Background：</strong>研究背景、问题陈述、研究目的</li>
<li><strong>Literature Review：</strong>已有研究梳理、Research Gap识别</li>
<li><strong>Research Questions / Objectives：</strong>明确的、可回答的研究问题</li>
<li><strong>Methodology：</strong>研究设计、数据收集方法、分析方法</li>
<li><strong>Timeline & Ethics：</strong>时间规划和伦理考量</li>
</ol>
<div class="article-callout"><strong>硕士vs博士Proposal</strong><br>硕士Proposal通常在2000-3000字左右，聚焦于一个明确的研究问题。博士Proposal更长，需要更深入的文献基础和更详细的方法论讨论。硕士Proposal展示的是你能独立完成一项研究的能力，不需要改变世界。</div>

<h2 id="s2">选题与Research Question</h2>
<p>好的选题三个标准：你感兴趣、有文献基础、在硕士论文的篇幅和时间内可完成。</p>
<p>Research Question要具体到可以操作化。比较："What is the impact of social media on mental health?"（太大）vs "How do university students in the UK perceive the relationship between Instagram usage frequency and academic stress?"（可操作）</p>

<h2 id="s3">Literature Review怎么写</h2>
<p>Proposal中的Literature Review不需要面面俱到，但需要做到两件事：一是证明你了解这个领域目前的研究状态，二是明确指出你的研究填补了什么空白（Research Gap）。</p>
<p>建议按主题而非按作者组织文献。从宽到窄：先讨论大的研究领域，逐步聚焦到你的具体研究问题。</p>

<h2 id="s4">Methodology部分</h2>
<p>Methodology是评审最看重的部分之一，因为它直接决定了你的研究是否可行。你需要回答：</p>
<ul>
<li>你采用什么研究范式？（实证主义/解释主义/实用主义）</li>
<li>定量还是定性？为什么？</li>
<li>数据从哪里来？（问卷、访谈、二手数据？）</li>
<li>样本量多大？如何获取参与者？</li>
<li>用什么方法分析数据？</li>
</ul>

<h2 id="s5">AI工具如何辅助写作</h2>
<p>AI工具可以帮助你在Proposal写作的几个环节提高效率，但使用时需要注意学术诚信：</p>
<ul>
<li><strong>文献检索：</strong>用AI工具快速定位相关文献，但一定要自己阅读原文并验证</li>
<li><strong>研究问题打磨：</strong>用AI帮你评估RQ的清晰度和可操作性</li>
<li><strong>方法论建议：</strong>了解不同研究方法的适用场景和优缺点</li>
<li><strong>写作优化：</strong>检查逻辑流、学术语气和段落结构</li>
</ul>
<p>记住：AI是辅助工具，不是代写工具。所有的思考、判断和学术观点都必须是你自己的。大多数英国大学允许使用AI辅助写作，但要求你在论文中声明AI的使用方式和范围。</p>

<h2 id="s6">常见被打回的原因</h2>
<ul>
<li><strong>研究问题太大：</strong>一篇硕士论文无法回答</li>
<li><strong>Literature Review只是罗列文献：</strong>缺乏批判性分析和Gap识别</li>
<li><strong>Methodology不清晰：</strong>没说清楚具体怎么做</li>
<li><strong>方法和问题不匹配：</strong>RQ是探索性的却选了定量方法</li>
</ul>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 29
    "phd-research-proposal怎么写-ai辅助工具实操演示-博士申请.html": """<article class="article-content">
<p class="article-lead">PhD Research Proposal是博士申请的核心——它决定了你是否能拿到offer，也决定了你未来三到四年的研究方向。与硕士Proposal不同，PhD Proposal需要展示更深的理论功底、更清晰的方法论思维，以及你对该领域做出原创贡献的能力。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">PhD Proposal和MSc Proposal的区别</a></li>
<li><a href="#s2">核心结构与写作要点</a></li>
<li><a href="#s3">如何展示原创贡献</a></li>
<li><a href="#s4">AI工具在博士申请中的角色</a></li>
<li><a href="#s5">如何让Proposal和套磁邮件互相配合</a></li>
</ol>
</nav>

<h2 id="s1">PhD Proposal和MSc Proposal的区别</h2>
<p>两者的核心区别在于"深度"和"贡献"：</p>
<ul>
<li><strong>篇幅：</strong>PhD Proposal通常在2000-5000字（不同学校要求不同），需要更详细的文献基础</li>
<li><strong>原创性要求：</strong>硕士论文可以在已有框架内做应用研究，博士论文需要对理论或方法有原创贡献</li>
<li><strong>方法论深度：</strong>需要更详细地讨论研究设计、认识论立场和方法论选择的理由</li>
<li><strong>文献要求：</strong>需要展示你对该领域研究脉络的深入理解，不仅仅是知道有哪些文献</li>
</ul>
<div class="article-callout"><strong>一个关键认识</strong><br>PhD Proposal不是你最终论文的缩小版。它是一个可信的起点——展示你有能力开展这项研究，并且这项研究有做的价值。很多博士生的最终论文方向都会在入学后调整，这完全正常。</div>

<h2 id="s2">核心结构与写作要点</h2>
<h3>Title</h3>
<p>明确、学术化，包含核心概念和研究范围。避免太宽泛的标题。</p>

<h3>Introduction</h3>
<p>开头三段就要让评审明白：你要研究什么问题、为什么这个问题重要、你打算怎么做。不要从"Since ancient times..."开始，直接切入问题。</p>

<h3>Literature Review</h3>
<p>这是PhD Proposal最见功底的部分。你需要展示对该领域的全面了解，更重要的是，展示你识别Research Gap的能力。从已有理论和实证研究中，推导出你的研究问题的必要性。</p>

<h3>Methodology</h3>
<p>讨论你的研究范式（哲学立场）、研究设计、数据收集方法和分析策略。如果是混合方法研究，需要说明定量和定性部分如何整合。</p>

<h3>Timeline</h3>
<p>用甘特图或表格展示三到四年的研究计划。要现实——允许出现意外和调整的空间。</p>

<h2 id="s3">如何展示原创贡献</h2>
<p>原创贡献不一定是颠覆性的发现。它可以是：</p>
<ul>
<li><strong>理论层面：</strong>将已有理论应用到新的context中，或提出理论的修正和扩展</li>
<li><strong>方法层面：</strong>开发新的测量工具、使用新的分析方法</li>
<li><strong>实证层面：</strong>在未被研究的地区、群体或时间段中收集新数据</li>
<li><strong>实践层面：</strong>为政策制定或行业实践提供新的证据基础</li>
</ul>

<h2 id="s4">AI工具在博士申请中的角色</h2>
<p>AI工具在PhD Proposal写作中可以发挥辅助作用，但必须明确边界：</p>
<ul>
<li><strong>可以做：</strong>帮你整理文献脉络、检查逻辑一致性、优化学术英语表达、模拟导师可能的提问</li>
<li><strong>不可以做：</strong>替你选题、替你写文献综述、替你设计方法论——这些是评审在评估你的能力</li>
</ul>
<p>记住，Proposal展示的是你本人的学术思维能力。如果你的Proposal和你在面试中展示的能力不匹配，教授会很快发现。</p>

<h2 id="s5">如何让Proposal和套磁邮件互相配合</h2>
<p>在申请流程中，套磁邮件通常先于正式Proposal。你的套磁邮件中提到的研究方向要和后来提交的Proposal一致。如果导师在套磁时给了方向性建议，把它融入Proposal中，这说明你在积极响应反馈。</p>
<p>有些导师会在套磁阶段就要求你提交一份简短的Research Proposal概要（500字左右），以此来评估是否值得进一步讨论。准备好这份概要能让你在第一轮筛选中占据优势。</p>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",

    # 30
    "英国大学要推出无ai考核-留学生必须了解的ai政策变化-学术诚信.html": """<article class="article-content">
<p class="article-lead">英国高等教育监管机构OfS（Office for Students）发布了一份重要报告，建议大学推进"无AI考核"模式。这不意味着AI会被全面禁止——但它发出了一个明确信号：学术诚信的标准正在收紧。作为留学生，你需要了解政策的走向、你所在学校的具体规定，以及你应该怎么做。</p>

<nav class="article-toc"><span class="toc-label">本文目录</span>
<ol>
<li><a href="#s1">OfS报告说了什么</a></li>
<li><a href="#s2">各学校的执行差异</a></li>
<li><a href="#s3">留学生的行动清单</a></li>
<li><a href="#s4">AI使用的安全边界</a></li>
</ol>
</nav>

<h2 id="s1">OfS报告说了什么</h2>
<p>OfS的报告核心建议有三层含义：</p>
<ol>
<li><strong>政策信号层面：</strong>高等教育监管方认为现有的考核方式在AI时代存在漏洞，需要调整。这不是一个强制命令，但它为各大学的政策制定提供了方向。</li>
<li><strong>考核改革方向：</strong>建议增加现场考核（如口试viva、现场写作、实验报告）的比重，减少纯粹的take-home essay在总成绩中的占比。</li>
<li><strong>检测技术跟进：</strong>虽然目前的AI检测工具准确率有限，但大学正在投入更多资源来开发和部署检测系统。</li>
</ol>
<div class="article-callout"><strong>关键信号</strong><br>这份报告的核心不是"禁止AI"，而是"确保考核能真实反映学生的能力"。理解这一点很重要——它意味着使用AI本身不一定是问题，但如果AI使用导致你的作业不能反映你的真实水平，那就是问题。</div>

<h2 id="s2">各学校的执行差异</h2>
<p>英国大学在AI政策上并没有统一标准，不同学校甚至不同学院的规定差异很大：</p>
<ul>
<li><strong>部分学校（如Manchester）：</strong>允许使用AI辅助，但要求在作业中声明AI的使用方式和范围，并在submission statement中确认哪些部分使用了AI辅助</li>
<li><strong>部分学校（如Sheffield、Birmingham）：</strong>对不同类型的作业设置不同级别的AI使用限制，某些考核完全禁止AI使用</li>
<li><strong>通用趋势：</strong>大多数学校不完全禁止AI，但要求透明使用并保留使用记录</li>
</ul>

<h2 id="s3">留学生的行动清单</h2>
<p>不管你在哪所学校，以下几件事情需要立刻做：</p>
<ol>
<li><strong>查阅你学校的AI政策：</strong>通常在学术诚信（Academic Integrity）页面或学生手册中可以找到</li>
<li><strong>确认你每门课的具体要求：</strong>不同课程可能有不同的AI使用规定，直接问module coordinator</li>
<li><strong>学习如何正确声明AI使用：</strong>大多数学校提供了AI使用声明的模板或指南</li>
<li><strong>保留AI使用记录：</strong>保存你与AI交互的完整记录（prompt和输出），以备后续需要时证明你的使用方式</li>
</ol>

<h2 id="s4">AI使用的安全边界</h2>
<p>无论学校政策如何变化，以下原则是通用的：</p>
<p><strong>安全的使用方式：</strong></p>
<ul>
<li>用AI帮你理解文献、解释复杂概念</li>
<li>用AI检查语法和学术英语表达</li>
<li>用AI生成研究思路的初步框架，然后自己充实和修改</li>
<li>用AI辅助数据分析（前提是你理解分析方法本身）</li>
</ul>
<p><strong>高风险的使用方式：</strong></p>
<ul>
<li>直接复制AI生成的段落，不做实质性修改</li>
<li>让AI生成文献引用（AI生成的引用经常是虚构的）</li>
<li>不声明AI使用就提交作业</li>
<li>用AI替代你本应独立完成的分析和思考</li>
</ul>
<p>底线是：AI是你的工具，不是你的代笔。你的论文中展示的分析能力、批判性思维和学术观点必须是你自己的。</p>

<div class="article-cta">
<strong>需要帮助？</strong>
<p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
<a href="/#chat" class="article-cta-btn">免费开始对话 →</a>
</div>
</article>""",
}

os.makedirs(CONTENT_DIR, exist_ok=True)
converted = 0
for page_file, html in ARTICLES.items():
    content_path = CONTENT_DIR / page_file
    content_path.write_text(html, encoding="utf-8")
    video_path = f"videos/{page_file}"
    result = subprocess.run(
        ["python3", CONVERT_SCRIPT, video_path, str(content_path)],
        capture_output=True, text=True
    )
    if result.returncode == 0:
        converted += 1
        print(f"✓ {page_file}")
    else:
        print(f"✗ {page_file}: {result.stderr.strip()}")

print(f"\nBatch 3 complete: {converted}/{len(ARTICLES)} pages converted")
