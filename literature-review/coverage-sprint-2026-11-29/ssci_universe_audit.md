# SSCI Communication 期刊母表核验

核验日期：2026-11-29。只读对照 BNU-CCR/Agent-EX 的 codex/social-identity-network-2x3 分支 journals_master.csv；原表共55条。

## 当前可采用的完整快照

- 最新可核：JCR 2025，2026年6月发布；罗马尼亚政府 UEFISCDI 公布的 category/edition 表。
- 官方发布说明：https://uefiscdi.gov.ro/scientometrie-baze-de-date
- 完整PDF：https://uefiscdi.gov.ro/resource-832709-JCR-2025.iunie-2026.site.pdf
- 已下载整个980页PDF；实际读取印刷页138–144的Communication类别，按原始字段提取全部记录；第139页另渲染目视核对。
- Communication 共227条，按该类别行的 Edition：93 SSCI + 134 ESCI；该类别行无SCIE/AHCI。期刊在其他类别/版本的多重收录另论。
- 93是2026年6月快照的SSCI数；不是2026年11月29日MJL实时认证数。未取得授权MJL全量导出。
- JSON：ssci_universe_jcr2025_2026.json；journals=93条SSCI，all_communication_records=227条全类别。

## 为并行扫描保留的旧快照

- 武汉大学图书馆：https://topj.lib.whu.edu.cn/searchxk1.asp?xk=466
- 版本：JCR 2024（2025年发布），页面显示2024影响因子；5页均已实际读取，20+20+20+20+14=94，每行均明确标SSCI。
- ssci_universe.json 保留94条及 source_sequence，供当前已分配的并行任务稳定引用。
- 新版93相对旧版94没有新增；仅旧第87条 TECHNICAL COMMUNICATION，ISSN 0049-3155，在新版Communication列表中未出现。仅登记快照差异，不推断移除原因或现实停刊状态。
- BGSU教学指南自称95条，与两份明确版本母表不一致，未用作总数依据。

## 与原55条期刊表对照

- 以ISSN/eISSN优先，规范化刊名辅助匹配所有英文记录。
- 旧94条中已有11条，尚缺83条；最新93条中已有11条，尚缺82条。
- 匹配ID：CMM, CR, CT, DJ, HCR, ICS, JCMC, JOC, NMS, PC, SMS。
- 原12个communication_draft中，CCR不在本快照Communication类别；因此不能计入SSCI母表分母。未据缺席将其自动标为ESCI。
- SSCR、AI and Ethics、Information Processing & Management均不在本快照Communication类别，不并入这93刊。SSCR在政府表SOCIAL SCIENCES, INTERDISCIPLINARY类别明确标SSCI。
- 已在原表出现只说明“登记了期刊”，不等于完成该刊文献检索或全文阅读。

## 新版93刊已匹配明细

| 期刊 | ISSN | 旧ID |
|---|---|---|
| Communication Methods and Measures | 1931-2458 | CMM |
| COMMUNICATION RESEARCH | 0093-6502 | CR |
| COMMUNICATION THEORY | 1050-3293 | CT |
| Digital Journalism | 2167-0811 | DJ |
| HUMAN COMMUNICATION RESEARCH | 0360-3989 | HCR |
| Information Communication & Society | 1369-118X | ICS |
| JOURNAL OF COMMUNICATION | 0021-9916 | JOC |
| Journal of Computer-Mediated Communication | 1083-6101 | JCMC |
| NEW MEDIA & SOCIETY | 1461-4448 | NMS |
| POLITICAL COMMUNICATION | 1058-4609 | PC |
| Social Media + Society | 2056-3051 | SMS |

## 新版93刊尚缺的82个标题

1. African Journalism Studies
2. Argumentation
3. Asian Journal of Communication
4. Chinese Journal of Communication
5. Communication & Sport
6. Communication and Critical-Cultural Studies
7. Communication Culture & Critique
8. COMMUNICATION MONOGRAPHS
9. Communications-European Journal of Communication Research
10. Continuum-Journal of Media & Cultural Studies
11. Convergence-The International Journal of Research into New Media Technologies
12. Critical Discourse Studies
13. CRITICAL STUDIES IN MEDIA COMMUNICATION
14. Cyberpsychology-Journal of Psychosocial Research on Cyberspace
15. Discourse & Communication
16. DISCOURSE & SOCIETY
17. Discourse Context & Media
18. DISCOURSE STUDIES
19. Environmental Communication-A Journal of Nature and Culture
20. EUROPEAN JOURNAL OF COMMUNICATION
21. Feminist Media Studies
22. Games and Culture
23. HEALTH COMMUNICATION
24. IEEE TRANSACTIONS ON PROFESSIONAL COMMUNICATION
25. INFORMATION SOCIETY
26. Interaction Studies
27. International Communication Gazette
28. International Journal of Advertising
29. International Journal of Business Communication
30. International Journal of Communication
31. INTERNATIONAL JOURNAL OF CONFLICT MANAGEMENT
32. International Journal of Mobile Communications
33. International Journal of Press-Politics
34. INTERNATIONAL JOURNAL OF PUBLIC OPINION RESEARCH
35. JAVNOST-THE PUBLIC
36. JOURNAL OF ADVERTISING
37. JOURNAL OF ADVERTISING RESEARCH
38. Journal of African Media Studies
39. JOURNAL OF APPLIED COMMUNICATION RESEARCH
40. JOURNAL OF BROADCASTING & ELECTRONIC MEDIA
41. JOURNAL OF BUSINESS AND TECHNICAL COMMUNICATION
42. Journal of Children and Media
43. JOURNAL OF HEALTH COMMUNICATION
44. Journal of Information Technology & Politics
45. JOURNAL OF LANGUAGE AND SOCIAL PSYCHOLOGY
46. JOURNAL OF MEDIA ECONOMICS
47. Journal of Media Ethics
48. Journal of Media Psychology-Theories Methods and Applications
49. Journal of Public Relations Research
50. JOURNAL OF SOCIAL AND PERSONAL RELATIONSHIPS
51. Journalism
52. JOURNALISM & MASS COMMUNICATION QUARTERLY
53. Journalism Practice
54. Journalism Studies
55. LANGUAGE & COMMUNICATION
56. Management Communication Quarterly
57. Mass Communication and Society
58. Media and Communication
59. MEDIA CULTURE & SOCIETY
60. Media International Australia
61. MEDIA PSYCHOLOGY
62. Mobile Media & Communication
63. NARRATIVE INQUIRY
64. PERSONAL RELATIONSHIPS
65. Policy and Internet
66. Psychology of Popular Media
67. PUBLIC OPINION QUARTERLY
68. PUBLIC RELATIONS REVIEW
69. PUBLIC UNDERSTANDING OF SCIENCE
70. QUARTERLY JOURNAL OF SPEECH
71. RESEARCH ON LANGUAGE AND SOCIAL INTERACTION
72. Rhetoric Society Quarterly
73. SCIENCE COMMUNICATION
74. Signs and Society
75. Social Semiotics
76. TELECOMMUNICATIONS POLICY
77. Television & New Media
78. Text & Talk
79. Tijdschrift voor Communicatiewetenschap
80. Translator
81. Visual Communication
82. WRITTEN COMMUNICATION

## 提取凭据

- PDF SHA-256: 33d40ee6edac587b56402b1fa62ace3313d6578f693ff876e5e9eee9c6528223
- 所有期刊保留源页号或导航页URL；保留完整源PDF及5个武大HTML页。
- 此文件核验检索分母，不认证各刊当前投稿政策，不给出全量文献检索完成率。
