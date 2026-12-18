#!/usr/bin/env python3
"""Batch 1: Generate article content for pages 1-10 and run conversion."""
import subprocess
from pathlib import Path

ARTICLES = {}

ARTICLES["什么是research-gap-一个视频讲透研究空白的本质-论文入门必看.html"] = '''<article class="article-content">
  <p class="article-lead">每个研究生在开题阶段都会被问到同一个问题："你的Research Gap是什么？"但大多数同学对Research Gap的理解只停留在"前人没研究过的东西"。这个定义不能说错，但远远不够。本文从评审视角出发，帮你真正理解Research Gap的本质，以及如何找到一个站得住脚的研究空白。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#what-is-gap">Research Gap的真正含义</a></li>
      <li><a href="#misconceptions">三个常见误区</a></li>
      <li><a href="#how-to-identify">如何系统地找到Gap</a></li>
      <li><a href="#validate">怎样验证你的Gap是否成立</a></li>
    </ol>
  </nav>

  <h2 id="what-is-gap">Research Gap的真正含义</h2>
  <p>Research Gap并不是简单的"没人研究过"。在学术语境中，Research Gap指的是现有文献在解释某个现象时存在的不足、矛盾或局限。它可以是理论上的空白，也可以是方法上的缺陷，还可以是在特定情境下缺乏实证检验。</p>
  <p>一个好的Research Gap需要满足两个条件：第一，你能用文献证明它确实存在；第二，填补这个空白对学术界或实践界有意义。如果你说"没有人研究过X"，但别人可以反问"那为什么要研究X"，这说明你的Gap缺乏研究意义（research significance）。</p>

  <div class="article-callout"><strong>核心区别</strong><br>Research Gap不等于Research Topic。Topic是你研究的领域，Gap是你在这个领域中要解决的具体问题。从Topic到Gap，需要经过大量的文献阅读和批判性思考。</div>

  <h2 id="misconceptions">三个常见误区</h2>
  <h3>误区一：把"没人做过"当作Gap</h3>
  <p>"没人研究过某地区的某现象"不一定构成Gap。导师会问：是因为没有数据？还是因为这个问题本身不重要？Research Gap需要论证其研究价值，而不仅仅指出空白的存在。</p>

  <h3>误区二：Gap太大</h3>
  <p>很多同学在Literature Review中得出的结论是"关于X的研究还很少"。这类Gap过于宽泛，无法指向一个具体的Research Question。你需要将Gap聚焦到一个可操作的层面，比如"现有研究未能解释X在Y条件下的表现"。</p>

  <h3>误区三：混淆实践问题和学术Gap</h3>
  <p>"房价太高"是一个社会问题，不是Research Gap。学术Gap需要在现有理论或实证研究的框架内提出。比如"现有文献对租赁市场中ESG因素对租金溢价的影响缺乏实证检验"，这才是一个合格的Gap。</p>

  <h2 id="how-to-identify">如何系统地找到Gap</h2>
  <p>找Gap不是灵感迸发，而是系统性的文献分析过程。以下是四个实用步骤：</p>
  <p>第一步，选定2-3篇高引用的综述文章（Review Article），仔细阅读其"Future Research Directions"部分。这些作者已经帮你指出了领域内的待解决问题。</p>
  <p>第二步，追踪这些综述发表后的新文献，看看哪些方向已经被人做了，哪些仍然是开放的。</p>
  <p>第三步，对比不同研究的结论，寻找矛盾之处。如果两项研究对同一问题得出了不同结论，这往往意味着有未被考虑的调节变量或方法论差异。</p>
  <p>第四步，考虑情境转换。一个在美国市场被验证的理论，在中国市场是否同样成立？这种跨情境的检验是非常常见的Gap来源。</p>

  <h2 id="validate">怎样验证你的Gap是否成立</h2>
  <p>找到一个可能的Gap后，你需要通过三个测试来验证它：</p>
  <p><strong>存在性测试：</strong>你能否用3-5篇文献明确证明这个Gap存在？如果你在Literature Review中无法说清楚"前人做了什么、没做什么"，那说明你对文献的掌握还不够。</p>
  <p><strong>重要性测试：</strong>填补这个Gap对理论发展或实践应用有什么贡献？导师和审稿人最关心的就是你的研究"so what"。</p>
  <p><strong>可行性测试：</strong>以你现有的时间、数据和方法，你能否实际填补这个Gap？一个好的Gap加上一个不可行的方案，等于零。</p>

  <div class="article-callout"><strong>评审视角提示</strong><br>在Proposal评审中，Research Gap是否清晰、是否有文献支撑，往往是决定通过与否的关键因素。导师最怕看到的就是你自己"发明"了一个Gap，却没有文献佐证。</div>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["research-gap其实分五种-找到你的论文属于哪一种-选题定位.html"] = '''<article class="article-content">
  <p class="article-lead">很多同学以为Research Gap只有一种：没人做过。但实际上，Research Gap至少可以分为五种类型。理解这些类型，不仅能帮你更精准地定位自己的研究，还能在Literature Review中展现出更强的批判性思维。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#type1">类型一：知识空白型 Knowledge Gap</a></li>
      <li><a href="#type2">类型二：方法缺陷型 Methodological Gap</a></li>
      <li><a href="#type3">类型三：理论应用型 Theoretical Gap</a></li>
      <li><a href="#type4">类型四：实证矛盾型 Empirical Gap</a></li>
      <li><a href="#type5">类型五：情境转移型 Contextual Gap</a></li>
      <li><a href="#choose">如何判断你的研究属于哪一种</a></li>
    </ol>
  </nav>

  <h2 id="type1">类型一：知识空白型 Knowledge Gap</h2>
  <p>这是最常见的Gap类型。某个话题或现象在现有文献中完全没有被研究过，或者研究非常有限。比如"目前尚无研究探讨区块链技术对英国商业地产估值流程的影响"。</p>
  <p>这种Gap的优势是容易论证其新颖性，但挑战在于你需要说清楚为什么这个空白值得填补。如果一个话题真的从未被研究过，你必须解释它为何重要。</p>

  <h2 id="type2">类型二：方法缺陷型 Methodological Gap</h2>
  <p>现有研究虽然探讨了某个问题，但所采用的方法存在局限。比如过去的研究都用问卷调查，但这个问题其实更适合用案例研究或实验法来探索。</p>
  <p>常见的方法缺陷包括：样本量太小、缺乏纵向数据、没有控制变量、定性研究缺乏系统性等。如果你能用更严谨的方法重新检验前人的发现，这就是一个合格的Gap。</p>

  <h2 id="type3">类型三：理论应用型 Theoretical Gap</h2>
  <p>某个理论在A领域被广泛应用，但从未被引入B领域。比如行为金融学中的Prospect Theory被大量用于股票市场研究，但在房地产投资决策中的应用还很少。</p>
  <p>这种Gap需要你论证两点：为什么这个理论适用于新领域，以及它能提供什么新的解释力。</p>

  <h2 id="type4">类型四：实证矛盾型 Empirical Gap</h2>
  <p>不同研究对同一问题得出了相互矛盾的结论。比如一些研究发现绿色建筑有租金溢价，另一些却发现没有显著影响。这种矛盾通常是因为样本、时间段、地区或方法不同造成的。</p>
  <p>你的研究可以尝试解释这些矛盾，比如引入调节变量或使用更全面的数据集。</p>

  <div class="article-callout"><strong>写作技巧</strong><br>在Literature Review中呈现实证矛盾时，不要简单罗列"A说是，B说不是"。你需要分析造成矛盾的可能原因，并以此引出你的研究问题。</div>

  <h2 id="type5">类型五：情境转移型 Contextual Gap</h2>
  <p>某个结论在特定地区、行业或时间段内被验证过，但尚未在其他情境中检验。比如"关于ESG披露对REITs股价影响的研究主要集中在美国市场，欧洲和亚太市场的证据很少"。</p>
  <p>这是对中国留学生特别友好的Gap类型，因为你可以利用对中国市场的了解，将一个成熟的研究框架应用到中国语境中。</p>

  <h2 id="choose">如何判断你的研究属于哪一种</h2>
  <p>在写Literature Review时，问自己以下问题：</p>
  <p>如果你发现某个话题的文献极少 &mdash; 这是Knowledge Gap。如果文献不少，但方法都很相似且有局限 &mdash; 这是Methodological Gap。如果某个理论从未在你的领域应用 &mdash; 这是Theoretical Gap。如果不同研究结论互相矛盾 &mdash; 这是Empirical Gap。如果结论只在特定情境下被验证 &mdash; 这是Contextual Gap。</p>
  <p>一个好的研究往往同时涉及多种Gap类型。比如你可以同时解决一个Contextual Gap（将美国的研究框架应用到英国）和一个Methodological Gap（使用机器学习方法替代传统回归分析）。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["读了三十篇论文还找不到gap-你的阅读方法可能错了-research-gap.html"] = '''<article class="article-content">
  <p class="article-lead">很多同学抱怨："我读了三十篇甚至五十篇论文，还是找不到Research Gap。"问题往往不在于读得不够多，而在于阅读方法不对。找Gap不是大海捞针，而是有策略、有框架的批判性阅读过程。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#wrong-way">为什么"读完再找"行不通</a></li>
      <li><a href="#strategy">带着问题读文献的四步法</a></li>
      <li><a href="#matrix">用文献矩阵加速Gap定位</a></li>
      <li><a href="#signals">Gap隐藏在文献的哪些位置</a></li>
    </ol>
  </nav>

  <h2 id="wrong-way">为什么"读完再找"行不通</h2>
  <p>很多同学的阅读方式是：打开论文，从Abstract读到Conclusion，做完笔记，再打开下一篇。这种线性阅读法的问题在于，你把每篇论文当作独立的信息源，而不是一个学术对话中的一个声音。</p>
  <p>找Gap需要的是对比阅读、批判阅读和结构化阅读。你不是在"学习知识"，而是在"寻找问题"。</p>

  <h2 id="strategy">带着问题读文献的四步法</h2>
  <p><strong>第一步：先读综述，建立地图。</strong>在你的主题领域中，找到2-3篇近五年的高引用综述文章（Systematic Review或Literature Review）。综述帮你快速了解这个领域做了什么、还有什么没做。</p>
  <p><strong>第二步：追踪引用链。</strong>从综述中找到关键的原始研究论文，然后用Google Scholar的"Cited by"功能，看看谁引用了这些论文。最新的引用论文往往代表这个领域的前沿。</p>
  <p><strong>第三步：对比方法和结论。</strong>把你读过的论文按照"研究问题-方法-主要发现"做横向对比。不同论文在方法上的差异、结论上的分歧，就是潜在的Gap所在。</p>
  <p><strong>第四步：关注作者自己指出的局限。</strong>每篇论文的Limitations和Future Research部分，实际上就是作者给后来者留下的Gap清单。</p>

  <div class="article-callout"><strong>高效阅读技巧</strong><br>不要试图精读每一篇论文。对大多数文献，你只需要读Abstract、Introduction的最后一段（研究目的）、Method的概述、Results的核心发现和Conclusion。只有与你的主题高度相关的论文才值得精读全文。</div>

  <h2 id="matrix">用文献矩阵加速Gap定位</h2>
  <p>Literature Matrix是一个简单但强大的工具。建一个表格，行是论文，列是关键维度：作者/年份、研究问题、理论框架、方法、样本、主要发现、局限性。</p>
  <p>当你填完10-15篇论文后，纵向扫描每一列。如果"方法"列几乎全是问卷调查，这可能是一个方法Gap。如果"样本"列集中在某个国家，这可能是一个情境Gap。如果"主要发现"列出现了矛盾的结论，这就是一个实证Gap。</p>

  <h2 id="signals">Gap隐藏在文献的哪些位置</h2>
  <p>Research Gap的线索通常隐藏在论文的以下位置：</p>
  <p><strong>Introduction部分</strong>的"However""Nevertheless""Despite"等转折词后面，作者往往会指出现有研究的不足。</p>
  <p><strong>Literature Review末尾</strong>的总结段落，作者会说"尽管已有大量研究，但关于X的理解仍然有限"。</p>
  <p><strong>Discussion部分</strong>的"This study has several limitations"段落，这是作者亲手写给你的Gap。</p>
  <p><strong>Conclusion部分</strong>的"Future research should..."句式，直接告诉你哪些方向值得继续探索。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["冷门research-gap能不能做-偏门选题的风险和机会-论文选题策略.html"] = '''<article class="article-content">
  <p class="article-lead">选了一个冷门的Research Gap，导师说"这个方向文献太少"。你开始犹豫：要不要换一个更安全的题目？冷门选题确实有风险，但也有独特的优势。关键在于你是否知道如何评估和管理这些风险。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#what-is-niche">什么算"冷门"Gap</a></li>
      <li><a href="#risks">冷门选题的三大风险</a></li>
      <li><a href="#opportunities">冷门选题的三大机会</a></li>
      <li><a href="#decision">如何决定要不要做</a></li>
    </ol>
  </nav>

  <h2 id="what-is-niche">什么算"冷门"Gap</h2>
  <p>冷门Gap不是指"没人做过"，而是指相关文献数量有限、缺乏成熟理论框架或者研究社区规模较小的方向。比如"英国共享办公空间的物业税评估方法"，能找到的直接相关文献可能只有个位数。</p>
  <p>但要区分两种情况：一种是"真正的前沿"，这个问题有现实意义但学术界还没来得及研究；另一种是"不值得研究"，这个问题因为缺乏理论意义或实践价值而无人问津。</p>

  <h2 id="risks">冷门选题的三大风险</h2>
  <p><strong>风险一：Literature Review难写。</strong>如果直接相关文献只有5-10篇，你的Literature Review会显得单薄。你需要扩大到相关领域来构建理论基础，这要求你有很强的跨领域整合能力。</p>
  <p><strong>风险二：找不到合适的理论框架。</strong>冷门领域往往缺乏现成的理论框架。你可能需要借用邻近领域的理论，这增加了论证难度。</p>
  <p><strong>风险三：评审不熟悉。</strong>如果你的答辩委员会对你的主题不了解，他们可能会对你的研究设计提出更多质疑。</p>

  <h2 id="opportunities">冷门选题的三大机会</h2>
  <p><strong>机会一：原创性高。</strong>冷门意味着竞争少。你的研究更容易成为该领域的开创性工作，这在学术出版中非常有价值。</p>
  <p><strong>机会二：数据可得性好。</strong>有些冷门领域之所以冷门，不是因为不重要，而是因为数据难获取。如果你恰好有数据优势（比如行业人脉、地域优势），这就是你的护城河。</p>
  <p><strong>机会三：实践影响力大。</strong>冷门学术领域往往是实践中的热点。你的研究可能直接回应行业需求。</p>

  <div class="article-callout"><strong>决策清单</strong><br>做冷门选题前，确认以下三点：1) 你能从相关领域借到足够的理论支撑；2) 你有获取必要数据的途径；3) 至少有一位导师或委员会成员了解或愿意了解这个领域。</div>

  <h2 id="decision">如何决定要不要做</h2>
  <p>问自己一个核心问题：你能否用现有的理论和方法工具来研究这个问题？如果答案是"可以，只是还没人在这个具体场景下做过"，那这个选题很可能是可行的。</p>
  <p>如果答案是"不行，我需要发明新的理论或方法"，那对于硕士论文来说风险太大，建议换一个更成熟的方向。博士论文可以承担更多风险，但也需要导师的支持。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["硕士论文选题不需要追热点-选题的正确打开方式-dissertation选题.html"] = '''<article class="article-content">
  <p class="article-lead">"AI那么火，我是不是应该写AI相关的论文？""ESG是热点，大家都在做。"每年开题季，总有同学觉得选题必须追热点。但对硕士论文来说，追热点往往是一个陷阱。好的选题不在于"新不新"，而在于"能不能做好"。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#trap">追热点的三个陷阱</a></li>
      <li><a href="#right-way">选题的正确打开方式</a></li>
      <li><a href="#sources">四个靠谱的选题来源</a></li>
      <li><a href="#test">选题自检清单</a></li>
    </ol>
  </nav>

  <h2 id="trap">追热点的三个陷阱</h2>
  <p><strong>陷阱一：文献不够用。</strong>热点之所以是热点，往往因为它比较新。这意味着高质量的学术文献可能非常有限。你的Literature Review会很难写，因为你缺乏足够的前人研究来搭建理论框架。</p>
  <p><strong>陷阱二：你不懂。</strong>追热点意味着你可能在选一个自己并不擅长的领域。写一篇10000-15000字的论文，你需要对主题有深度理解。如果选了一个自己完全陌生的领域，光是补课就会耗去大量时间。</p>
  <p><strong>陷阱三：方向变化快。</strong>热点话题的政策和实践进展很快。你半年前定的选题，到你写完论文时可能已经过时了。</p>

  <h2 id="right-way">选题的正确打开方式</h2>
  <p>好的选题应该满足三个条件：</p>
  <p><strong>你感兴趣：</strong>你将花3-6个月甚至更长时间和这个题目相处。如果你对它没有基本的兴趣，写作过程会非常痛苦。</p>
  <p><strong>你有基础：</strong>课程作业、实习经历或个人经验中，你是否对某个领域有一定的积累？有基础意味着你更容易找到Research Gap，也更容易理解文献。</p>
  <p><strong>可操作：</strong>在导师能指导、数据能获取、时间够用的前提下，这个题目你能完成吗？可操作性是很多同学忽视的关键因素。</p>

  <h2 id="sources">四个靠谱的选题来源</h2>
  <p><strong>课程作业延伸：</strong>某门课的Essay或Coursework中，你是否对某个话题特别感兴趣？课程作业是天然的选题起点，因为你已经有了初步的文献积累。</p>
  <p><strong>导师的研究领域：</strong>在导师擅长的领域选题，意味着你能得到更专业的指导。很多导师也欢迎学生做与他们研究相关的课题。</p>
  <p><strong>行业实践问题：</strong>如果你有相关行业的实习或工作经验，你可能知道行业中有哪些未解决的问题。把实践问题转化为学术问题，这种选题往往既有理论意义又有实践价值。</p>
  <p><strong>现有文献的Future Research：</strong>高质量论文的结尾通常会指出未来研究方向。这些是作者经过深度研究后给出的建议，往往是可行的选题来源。</p>

  <div class="article-callout"><strong>硕士vs博士选题</strong><br>硕士论文的选题应该"小而精"。你不需要开创一个新领域，只需要在一个具体的问题上做出扎实的贡献。把一个小问题做透，远比一个大问题做浅要好。</div>

  <h2 id="test">选题自检清单</h2>
  <p>在确定选题前，用这五个问题自检：</p>
  <p>1. 我能用一句话说清楚我要研究什么吗？如果不能，说明你的选题还不够聚焦。</p>
  <p>2. 我能找到至少20篇直接相关的学术文献吗？如果找不到，要么你的关键词不对，要么这个方向文献确实不够。</p>
  <p>3. 我的导师对这个方向有指导能力吗？选一个导师不熟悉的领域，你将很难得到有效的反馈。</p>
  <p>4. 我能在规定时间内获取到所需的数据吗？数据可得性是决定选题成败的关键因素。</p>
  <p>5. 完成这个研究后，我能说出它的贡献是什么吗？如果你自己都说不清"so what"，评审老师更不会买账。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["research-question太宽泛-你的rq可能根本无法研究-硕士论文写作.html"] = '''<article class="article-content">
  <p class="article-lead">"你的Research Question太宽泛了"是导师在开题阶段最常说的一句话。但很多同学听到后的反应是"那我缩小一点"，然后换了一个稍微具体一点的表述，本质上没有变化。这篇文章帮你理解"宽泛"到底意味着什么，以及怎样把一个无法研究的问题变成一个可操作的Research Question。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#why-broad">为什么RQ会太宽泛</a></li>
      <li><a href="#signs">宽泛RQ的四个信号</a></li>
      <li><a href="#fix">怎样收窄你的Research Question</a></li>
      <li><a href="#examples">好RQ vs 坏RQ对比</a></li>
    </ol>
  </nav>

  <h2 id="why-broad">为什么RQ会太宽泛</h2>
  <p>Research Question宽泛的根本原因是你还处于Research Topic的阶段，没有完成从Topic到Question的转化。Topic是一个领域（比如"绿色建筑"），Question是这个领域中一个具体的、可回答的问题。</p>
  <p>另一个常见原因是对文献的掌握不够深入。如果你只读了十来篇论文，你对这个领域的理解还停留在表面，自然提不出精准的问题。</p>

  <h2 id="signs">宽泛RQ的四个信号</h2>
  <p><strong>信号一：你的RQ可以写一本书。</strong>如果你的Research Question需要几百页才能回答，那它一定太大了。硕士论文只有10000-15000字，你的RQ必须能在这个篇幅内得到充分的回答。</p>
  <p><strong>信号二：你不知道用什么方法研究。</strong>一个好的RQ应该自然指向一种或几种研究方法。如果你看着自己的问题，完全不知道该怎么设计研究，这通常意味着问题太大或太模糊。</p>
  <p><strong>信号三：你无法明确界定变量。</strong>在定量研究中，你应该能清楚地说出你的自变量和因变量分别是什么。如果不能，说明你的RQ还需要进一步细化。</p>
  <p><strong>信号四：你的RQ中没有限定条件。</strong>一个好的RQ通常包含时间范围、地域范围、研究对象等限定条件。比如"影响房价的因素有哪些"太宽泛，但"2015-2023年间影响曼彻斯特学区住宅价格的ESG因素"就具体得多。</p>

  <div class="article-callout"><strong>简单测试</strong><br>如果你把RQ发给导师，导师能否在不问追加问题的情况下理解你要做什么？如果需要追问"具体什么？什么范围？什么方法？"，那你的RQ就还不够清晰。</div>

  <h2 id="fix">怎样收窄你的Research Question</h2>
  <p>收窄RQ的核心策略是增加限定条件。从以下四个维度思考：</p>
  <p><strong>限定研究对象：</strong>"企业"太大，"英国上市REITs"就具体了。"学生"太大，"英国罗素集团大学的中国硕士研究生"就明确了。</p>
  <p><strong>限定时间范围：</strong>大多数研究需要明确的时间窗口。"近十年"比"一直以来"好，"2018-2023年"比"近十年"更好。</p>
  <p><strong>限定理论视角：</strong>用一个具体的理论框架来切入问题。比如不是笼统地研究"ESG的影响"，而是"从利益相关者理论视角分析ESG披露的影响"。</p>
  <p><strong>限定变量关系：</strong>明确你要研究的是什么和什么之间的关系。是因果关系、相关关系还是调节/中介关系？</p>

  <h2 id="examples">好RQ vs 坏RQ对比</h2>
  <p><strong>太宽泛：</strong>"What are the factors affecting property prices?"</p>
  <p><strong>收窄后：</strong>"To what extent does proximity to green spaces affect residential property prices in Greater Manchester between 2018 and 2023?"</p>
  <p><strong>太宽泛：</strong>"How does ESG impact REITs?"</p>
  <p><strong>收窄后：</strong>"What is the relationship between ESG disclosure scores and total shareholder return among UK-listed REITs from 2019 to 2023?"</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["导师说你题目太大-五步缩小法帮你聚焦研究范围-research-question.html"] = '''<article class="article-content">
  <p class="article-lead">导师说"你的题目太大"，是开题阶段最常见的反馈之一。但"缩小题目"不是简单地在标题里加几个限定词。本文提供一个系统的五步缩小法，帮你从一个宽泛的兴趣点逐步收窄到一个可操作的Research Question。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#step1">第一步：确定大方向</a></li>
      <li><a href="#step2">第二步：缩小到具体现象</a></li>
      <li><a href="#step3">第三步：加入理论视角</a></li>
      <li><a href="#step4">第四步：限定情境条件</a></li>
      <li><a href="#step5">第五步：形成可检验的问题</a></li>
    </ol>
  </nav>

  <h2 id="step1">第一步：确定大方向</h2>
  <p>从你的兴趣或课程积累出发，确定一个大的研究领域。比如"房地产金融""可持续建筑""城市规划"。这个阶段不需要具体，只需要知道你想研究什么方向。</p>

  <h2 id="step2">第二步：缩小到具体现象</h2>
  <p>在大方向中，找到一个你特别感兴趣的具体现象或问题。从"房地产金融"可以缩小到"REITs的业绩表现"，从"可持续建筑"可以缩小到"绿色认证对商业物业价值的影响"。</p>
  <p>这一步需要文献阅读来帮助你发现具体的研究话题。读5-10篇最新的综述文章，标记出你觉得有趣的细分方向。</p>

  <h2 id="step3">第三步：加入理论视角</h2>
  <p>理论视角是你研究的"镜头"。同样的现象，从不同的理论出发会产生不同的研究问题。比如研究"ESG对REITs的影响"：</p>
  <p>从信号理论出发，你会关注ESG信息如何减少信息不对称。从利益相关者理论出发，你会关注ESG如何平衡不同利益相关者的需求。从制度理论出发，你会关注ESG政策和法规如何塑造企业行为。</p>
  <p>选择一个理论视角，你的研究就有了独特的分析角度。</p>

  <div class="article-callout"><strong>理论选择技巧</strong><br>不要选你完全不懂的理论。最好选择你在课程中学过的、或者在文献中频繁遇到的理论。陌生理论的学习成本会拖慢你整个研究进度。</div>

  <h2 id="step4">第四步：限定情境条件</h2>
  <p>给你的研究加上明确的边界条件，包括：</p>
  <p><strong>地域：</strong>英国、美国、中国、还是跨国比较？地域不同，数据来源和制度环境都不同。</p>
  <p><strong>时间：</strong>研究什么时间段的数据？时间范围要与你的研究问题和数据可得性匹配。</p>
  <p><strong>对象：</strong>你研究的是所有企业、还是特定行业、特定规模的企业？</p>
  <p><strong>变量：</strong>你关注的具体是哪个维度？比如"ESG"可以拆分为E、S、G三个维度，或者进一步细分为碳排放、员工多样性、董事会独立性等。</p>

  <h2 id="step5">第五步：形成可检验的问题</h2>
  <p>经过前四步，你应该能用一个清晰的句子表述你的Research Question。一个好的RQ通常包含：研究对象 + 变量关系 + 情境条件。</p>
  <p>比如："在2018-2023年间，ESG披露评分对英国上市REITs股东总回报的影响是什么？"</p>
  <p>这个RQ有明确的自变量（ESG披露评分）、因变量（股东总回报）、研究对象（英国上市REITs）和时间范围（2018-2023）。导师看到这样的问题，一眼就能判断它是否可行。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["五步收窄研究题目-一个完整的例子-论文lab.html"] = '''<article class="article-content">
  <p class="article-lead">上一篇我们讲了"五步缩小法"的理论框架。这篇文章用一个完整的真实例子，带你走一遍从"我想研究房价"到形成一个合格Research Question的全过程。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#start">起点："我想研究房价"</a></li>
      <li><a href="#narrow1">第一次收窄：从房价到特定市场</a></li>
      <li><a href="#narrow2">第二次收窄：加入具体变量</a></li>
      <li><a href="#narrow3">第三次收窄：引入理论框架</a></li>
      <li><a href="#final">最终的Research Question</a></li>
      <li><a href="#verify">验证：这个RQ够好吗</a></li>
    </ol>
  </nav>

  <h2 id="start">起点："我想研究房价"</h2>
  <p>几乎每个房地产方向的学生都会以"房价"作为起点。这三个字就是一个Research Topic。它太宽泛了，因为影响房价的因素有上百个，全球每天有成千上万篇关于房价的研究。你不可能在一篇硕士论文中覆盖所有方面。</p>

  <h2 id="narrow1">第一次收窄：从房价到特定市场</h2>
  <p>首先限定地域和物业类型。"房价"可以是住宅、商业、工业。可以是伦敦、曼彻斯特、全英国。</p>
  <p>假设你选择了"英国住宅市场"。这已经比"房价"具体多了，但仍然太大。英国住宅市场的研究文献非常丰富，你需要找到自己的切入点。</p>

  <h2 id="narrow2">第二次收窄：加入具体变量</h2>
  <p>在阅读文献的过程中，你发现近年来关于"绿色特征"与住宅价格关系的研究越来越多。比如EPC评级（Energy Performance Certificate）对房价的影响。</p>
  <p>现在你的方向变成了"EPC评级对英国住宅价格的影响"。自变量是EPC评级，因变量是住宅价格。但这个话题在英国已经有不少研究了。</p>

  <h2 id="narrow3">第三次收窄：引入理论框架</h2>
  <p>你继续读文献，发现大多数研究使用的是特征价格模型（Hedonic Pricing Model），关注的是买卖市场。但租赁市场的研究相对较少。而且，你发现信息不对称理论（Information Asymmetry Theory）可以解释为什么EPC评级在某些市场有效、在另一些市场无效。</p>
  <p>你决定从信息不对称的视角来研究这个问题，并且聚焦在租赁市场。</p>

  <div class="article-callout"><strong>为什么选租赁市场？</strong><br>因为你在文献中发现了一个Gap：关于EPC评级对租金溢价的影响，英国的实证证据有限，且现有研究结论存在矛盾。这个Gap给了你研究的理由。</div>

  <h2 id="final">最终的Research Question</h2>
  <p>经过三轮收窄，你的Research Question变成了：</p>
  <p>"To what extent does EPC rating affect rental premiums in the English private rental sector, and how does information asymmetry between landlords and tenants moderate this relationship?"</p>
  <p>这个RQ有清晰的自变量（EPC评级）、因变量（租金溢价）、调节变量（信息不对称）、研究对象（英格兰私人租赁市场），以及隐含的理论框架（信息不对称理论）。</p>

  <h2 id="verify">验证：这个RQ够好吗</h2>
  <p>用三个标准验证：</p>
  <p><strong>可回答：</strong>你可以通过收集EPC数据和租金数据来回答这个问题。数据来源（如MHCLG的EPC公开数据库和Rightmove/Zoopla的租金数据）是明确的。</p>
  <p><strong>有贡献：</strong>你的研究填补了英国租赁市场中EPC与租金关系的实证空白，同时引入了信息不对称这个新的分析维度。</p>
  <p><strong>可操作：</strong>在硕士论文的时间和篇幅限制内，这个研究是可以完成的。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["research-proposal的六个核心部分拆解-手把手教你写研究计划.html"] = '''<article class="article-content">
  <p class="article-lead">无论是硕士Dissertation Proposal还是博士Research Proposal，其核心结构是一致的。理解每个部分的目的和要求，是写出一份高质量Proposal的基础。本文逐一拆解Research Proposal的六个核心部分，帮你理解每个部分该写什么、怎么写、常见的坑在哪里。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#intro">Introduction &amp; Research Context</a></li>
      <li><a href="#lr">Literature Review</a></li>
      <li><a href="#rq">Research Questions &amp; Objectives</a></li>
      <li><a href="#method">Methodology</a></li>
      <li><a href="#timeline">Timeline &amp; Feasibility</a></li>
      <li><a href="#refs">References</a></li>
    </ol>
  </nav>

  <h2 id="intro">Introduction &amp; Research Context</h2>
  <p>Introduction的任务是回答"为什么要做这个研究"。你需要在开篇就抓住读者的注意力，说明这个研究回应的是什么现实问题或学术空白。</p>
  <p>一个好的Introduction通常遵循"倒三角"结构：从宏观背景（行业趋势、政策变化）开始，逐步聚焦到你的具体研究领域，最后明确你的研究目的。</p>
  <p>常见错误：写太多背景信息而没有引出研究问题；或者直接跳到研究问题，缺少铺垫。</p>

  <h2 id="lr">Literature Review</h2>
  <p>Literature Review不是文献摘要的堆砌，而是一个有逻辑的学术论证过程。它的核心任务是证明你的Research Gap确实存在。</p>
  <p>在Proposal阶段，Literature Review通常是精简版，重点展示你对关键文献的掌握和批判性分析能力。你需要展现你知道这个领域做了什么（已有研究）、没做什么（Gap）、以及为什么你的研究能填补这个Gap。</p>

  <div class="article-callout"><strong>Proposal vs Dissertation的LR区别</strong><br>Proposal中的LR是"预览版"，重点在于证明Gap存在和你对领域的理解。Dissertation中的LR是"完整版"，需要更全面的文献覆盖和更深入的批判分析。</div>

  <h2 id="rq">Research Questions &amp; Objectives</h2>
  <p>Research Questions是你的研究要回答的具体问题。Research Objectives是你为了回答这些问题要完成的具体任务。</p>
  <p>硕士论文通常有1个主要Research Question和2-3个Sub-questions。每个Sub-question对应一个Research Objective。Objectives通常用动词开头，如"To examine...""To investigate...""To evaluate..."。</p>

  <h2 id="method">Methodology</h2>
  <p>Methodology部分需要说明你准备怎么做研究。它包括研究设计（Research Design）、数据收集方法（Data Collection）、数据分析方法（Data Analysis）和研究伦理（Ethics）。</p>
  <p>关键是要论证你的方法选择是合理的，即为什么这种方法最适合回答你的Research Question。不要只描述方法本身，还要解释为什么选择这种方法而不是其他方法。</p>

  <h2 id="timeline">Timeline &amp; Feasibility</h2>
  <p>Timeline展示你对整个研究过程的规划。用甘特图或表格列出每个阶段的起止时间：文献综述、数据收集、数据分析、写作、修改。</p>
  <p>Feasibility要说明你的研究在时间、资源和伦理方面是可行的。如果需要伦理审批（比如涉及人类参与者的访谈研究），需要在这里提及。</p>

  <h2 id="refs">References</h2>
  <p>虽然References看起来只是格式问题，但它反映了你的文献覆盖面和学术规范意识。确保：所有在正文中引用的文献都出现在References中；使用统一的引用格式（通常是Harvard或APA）；包含足够数量的近五年文献。</p>

  <div class="article-cta">
    <strong>需要帮助？</strong>
    <p>论文搭子来了 (Proposal Bro) 可以帮你完成从选题到完整Proposal的全过程。</p>
    <a href="/#chat" class="article-cta-btn">免费开始对话 &rarr;</a>
  </div>
</article>'''

ARTICLES["proposal被导师打回怎么办-常见原因和修改策略-论文proposal.html"] = '''<article class="article-content">
  <p class="article-lead">Proposal被导师打回是正常的。事实上，大多数同学的第一稿都不会一次通过。关键不在于"被打回"这件事本身，而在于你能否准确理解导师的反馈并做出有效修改。本文分析Proposal被打回的四个最常见原因，以及对应的修改策略。</p>

  <nav class="article-toc"><span class="toc-label">本文目录</span>
    <ol>
      <li><a href="#reason1">原因一：Research Question不清晰</a></li>
      <li><a href="#reason2">原因二：Literature Review缺乏批判性</a></li>
      <li><a href="#reason3">原因三：方法论论证不足</a></li>
      <li><a href="#reason4">原因四：缺乏可行性论证</a></li>
      <li><a href="#strategy">系统性修改策略</a></li>
    </ol>
  </nav>

  <h2 id="reason1">原因一：Research Question不清晰</h2>
  <p>这是最常见的被打回原因。导师的反馈可能是"你到底要研究什么？""你的问题太大了""这不像一个可以回答的问题"。</p>
  <p><strong>修改策略：</strong>重新审视你的RQ，确保它包含明确的变量、研究对象和情境条件。用FINER标准检验你的RQ：Feasible（可行）、Interesting（有趣）、Novel（新颖）、Ethical（合伦理）、Relevant（相关）。</p>

  <h2 id="reason2">原因二：Literature Review缺乏批判性</h2>
  <p>导师可能说"你只是在总结别人的研究""你的LR太descriptive了"。这意味着你把文献综述写成了读书笔记，缺少自己的分析和评价。</p>
  <p><strong>修改策略：</strong>对每篇文献不要只写"作者发现了什么"，还要评价"这个发现有什么局限""不同研究之间有什么矛盾""这些研究整体上遗漏了什么"。Literature Review的目的是通过对文献的批判性分析来引出你的Research Gap。</p>

  <div class="article-callout"><strong>批判性分析的信号词</strong><br>在LR中使用以下句式来展现批判性：However, this study did not consider...；Although A found X, B's contrasting finding suggests...；A limitation of the existing evidence is...；These studies collectively fail to address...</div>

  <h2 id="reason3">原因三：方法论论证不足</h2>
  <p>导师可能问"为什么选这个方法？""你的样本怎么选？""你怎么保证数据质量？"这说明你的Methodology部分只描述了"我要做什么"，没有解释"为什么这么做"。</p>
  <p><strong>修改策略：</strong>为每个方法选择提供学术论证。引用方法论文献来支持你的选择。比如"本研究采用案例研究法，因为根据Yin (2018)，当研究问题是'how'或'why'类型且研究者无法控制研究对象时，案例研究是最合适的策略。"</p>

  <h2 id="reason4">原因四：缺乏可行性论证</h2>
  <p>导师可能说"你真的能拿到这些数据吗？""时间够吗？"这表明你没有充分考虑研究的实际操作层面。</p>
  <p><strong>修改策略：</strong>在Methodology中加入详细的数据获取计划。说明数据来源是什么、你是否已经确认数据可得、预计的样本量是多少。在Timeline中留出足够的缓冲时间。</p>

  <h2 id="strategy">系统性修改策略</h2>
  <p>收到导师反馈后，不要急着改。先做三件事：</p>
  <p>第一，把所有反馈意见整理成清单，按优先级排序。结构性问题（RQ不清晰、缺少理论框架）优先于细节问题（格式、措辞）。</p>
  <p>第二，对每条反馈写一句话的回应方案。这帮助你确认自己真的理解了导师的意思。</p>
  <p>第三，如果有不确定的反馈，主动约导师讨论。带着你的理解和修改方案去见导师，远比带着疑问更高效。</p>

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
