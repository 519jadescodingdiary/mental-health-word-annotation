# Results

Human label distribution: CLINICAL 6, EVERYDAY 24, NONEMOTIONAL 30, UNCLEAR 0

## Human vs. LLM agreement

Items compared: 60
Raw agreement: 73%
Cohen's kappa: 0.52
Krippendorff's alpha (nominal): 0.51

Confusion table (rows: human, columns: LLM)

| | CLINICAL | EVERYDAY | NONEMOTIONAL | UNCLEAR |
|---|---|---|---|---|
| CLINICAL | 2 | 3 | 1 | 0 |
| EVERYDAY | 2 | 12 | 10 | 0 |
| NONEMOTIONAL | 0 | 0 | 30 | 0 |
| UNCLEAR | 0 | 0 | 0 | 0 |

Agreement by target word: anxious 33% (n=15), depressed 100% (n=15), depression 100% (n=15), panic 60% (n=15)

Disagreements (16):

- item_002 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: The government was most anxious that there be a respectable response.
- item_006 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: By this time Woodruff had accurately measured Pike as a man of great personal pride, a man who would fly into a towering rage if his integrity were questioned, and who would be anxious to avenge himself.
- item_009 [anxious] human=EVERYDAY, LLM=CLINICAL: The most striking aspect of the interaction demonstrated is the marked decrement in performance suffered by the highly anxious children in unstructured schools.
- item_011 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: I was anxious to hear about those dazzling days on the Great White Way.
- item_016 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: She seemed so anxious to go on the stage that some of her friends in the cocktail circuit set up a practical joke.
- item_019 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: After the tin market collapse in 1985, when the International Tin Council buffer stock ran out of funds, cocoa delegates are anxious to install safeguards in the cocoa market mechanism, they said.
- item_020 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: Carrington said, "I am of course anxious to help in any way I can, provided that both Greece and Turkey, and the other allies, wish me to do so."
- item_026 [panic] human=EVERYDAY, LLM=NONEMOTIONAL: The government is determined to ride out the latest sharp rise of the yen without taking panic measures because it expects the currency's appreciation to prove temporary, senior officials said.
- item_028 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: "One factor against a trade war may be that Washington is not anxious to push Nakasone into his grave," Sterling said.
- item_029 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: MITI, anxious to salvage the bilateral agreement, has been pressing chip makers to limit production in the hope that will boost domestic chip prices and reduce the incentive to export.
- item_030 [anxious] human=EVERYDAY, LLM=NONEMOTIONAL: A Mexican justice of the peace had issue a writ against Chavez for taking part in the "murder" of Manuel Gonzales so he and his father were anxious to be taken out of danger.
- item_041 [panic] human=CLINICAL, LLM=EVERYDAY: The quake, which in Colombia measured between 6.5 and seven on the 12-point international Mercalli scale, caused panic among residents but no injuries were reported.
- item_043 [panic] human=CLINICAL, LLM=NONEMOTIONAL: "There was a wave of panic buying early in the morning as people tried to cover gaps and build long riyal positions," said one dealer.
- item_047 [panic] human=EVERYDAY, LLM=CLINICAL: Soon Mrs. B.'s fears threatened to burst into a full-blown panic concerning the welfare of the entire family.
- item_050 [panic] human=CLINICAL, LLM=EVERYDAY: Your propaganda and missstatements will not panic our board." Dart, in its previous letter, had alleged that Supermarkets General executives were seeking millions of dollar in severance and tax payments from Dart.
- item_052 [panic] human=CLINICAL, LLM=EVERYDAY: Later, she apologized for the long scratch across his face, tried to explain she couldn't help herself, that the panic arose in her unwanted.

# Codebook v2 round (anxious and panic items only)

## Baseline: human vs. LLM under v1, same items

Items compared: 30
Raw agreement: 47%
Cohen's kappa: 0.18
Krippendorff's alpha (nominal): 0.12

Confusion table (rows: human_v1, columns: LLM_v1)

| | CLINICAL | EVERYDAY | NONEMOTIONAL | UNCLEAR |
|---|---|---|---|---|
| CLINICAL | 1 | 3 | 1 | 0 |
| EVERYDAY | 2 | 8 | 10 | 0 |
| NONEMOTIONAL | 0 | 0 | 5 | 0 |
| UNCLEAR | 0 | 0 | 0 | 0 |

Agreement by target word: anxious 33% (n=15), panic 60% (n=15)

Disagreements (16):

- item_002 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: The government was most anxious that there be a respectable response.
- item_006 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: By this time Woodruff had accurately measured Pike as a man of great personal pride, a man who would fly into a towering rage if his integrity were questioned, and who would be anxious to avenge himself.
- item_009 [anxious] human_v1=EVERYDAY, LLM_v1=CLINICAL: The most striking aspect of the interaction demonstrated is the marked decrement in performance suffered by the highly anxious children in unstructured schools.
- item_011 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: I was anxious to hear about those dazzling days on the Great White Way.
- item_016 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: She seemed so anxious to go on the stage that some of her friends in the cocktail circuit set up a practical joke.
- item_019 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: After the tin market collapse in 1985, when the International Tin Council buffer stock ran out of funds, cocoa delegates are anxious to install safeguards in the cocoa market mechanism, they said.
- item_020 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: Carrington said, "I am of course anxious to help in any way I can, provided that both Greece and Turkey, and the other allies, wish me to do so."
- item_026 [panic] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: The government is determined to ride out the latest sharp rise of the yen without taking panic measures because it expects the currency's appreciation to prove temporary, senior officials said.
- item_028 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: "One factor against a trade war may be that Washington is not anxious to push Nakasone into his grave," Sterling said.
- item_029 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: MITI, anxious to salvage the bilateral agreement, has been pressing chip makers to limit production in the hope that will boost domestic chip prices and reduce the incentive to export.
- item_030 [anxious] human_v1=EVERYDAY, LLM_v1=NONEMOTIONAL: A Mexican justice of the peace had issue a writ against Chavez for taking part in the "murder" of Manuel Gonzales so he and his father were anxious to be taken out of danger.
- item_041 [panic] human_v1=CLINICAL, LLM_v1=EVERYDAY: The quake, which in Colombia measured between 6.5 and seven on the 12-point international Mercalli scale, caused panic among residents but no injuries were reported.
- item_043 [panic] human_v1=CLINICAL, LLM_v1=NONEMOTIONAL: "There was a wave of panic buying early in the morning as people tried to cover gaps and build long riyal positions," said one dealer.
- item_047 [panic] human_v1=EVERYDAY, LLM_v1=CLINICAL: Soon Mrs. B.'s fears threatened to burst into a full-blown panic concerning the welfare of the entire family.
- item_050 [panic] human_v1=CLINICAL, LLM_v1=EVERYDAY: Your propaganda and missstatements will not panic our board." Dart, in its previous letter, had alleged that Supermarkets General executives were seeking millions of dollar in severance and tax payments from Dart.
- item_052 [panic] human_v1=CLINICAL, LLM_v1=EVERYDAY: Later, she apologized for the long scratch across his face, tried to explain she couldn't help herself, that the panic arose in her unwanted.

## Human vs. LLM under v2

Items compared: 30
Raw agreement: 80%
Cohen's kappa: 0.63
Krippendorff's alpha (nominal): 0.63

Confusion table (rows: human_v2, columns: LLM_v2)

| | CLINICAL | EVERYDAY | NONEMOTIONAL | UNCLEAR |
|---|---|---|---|---|
| CLINICAL | 0 | 0 | 0 | 0 |
| EVERYDAY | 3 | 9 | 1 | 0 |
| NONEMOTIONAL | 0 | 2 | 15 | 0 |
| UNCLEAR | 0 | 0 | 0 | 0 |

Agreement by target word: anxious 80% (n=15), panic 80% (n=15)

Disagreements (6):

- item_009 [anxious] human_v2=EVERYDAY, LLM_v2=CLINICAL: The most striking aspect of the interaction demonstrated is the marked decrement in performance suffered by the highly anxious children in unstructured schools.
- item_030 [anxious] human_v2=NONEMOTIONAL, LLM_v2=EVERYDAY: A Mexican justice of the peace had issue a writ against Chavez for taking part in the "murder" of Manuel Gonzales so he and his father were anxious to be taken out of danger.
- item_032 [anxious] human_v2=EVERYDAY, LLM_v2=CLINICAL: Yet the highly anxious child suffered a tremendous disadvantage only in the unstructured school, and performed as well or better than average in the structured setting.
- item_036 [panic] human_v2=NONEMOTIONAL, LLM_v2=EVERYDAY: It could be argued that any fellowship which centers in residential neighborhoods is doomed to become an expression of the panic for stable identity among the middle classes.
- item_047 [panic] human_v2=EVERYDAY, LLM_v2=CLINICAL: Soon Mrs. B.'s fears threatened to burst into a full-blown panic concerning the welfare of the entire family.
- item_050 [panic] human_v2=EVERYDAY, LLM_v2=NONEMOTIONAL: Your propaganda and missstatements will not panic our board." Dart, in its previous letter, had alleged that Supermarkets General executives were seeking millions of dollar in severance and tax payments from Dart.

## Human v1 vs. human v2 (which labels changed)

Items compared: 30
Raw agreement: 47%
Cohen's kappa: 0.14
Krippendorff's alpha (nominal): 0.06

Confusion table (rows: v1, columns: v2)

| | CLINICAL | EVERYDAY | NONEMOTIONAL | UNCLEAR |
|---|---|---|---|---|
| CLINICAL | 0 | 4 | 1 | 0 |
| EVERYDAY | 0 | 9 | 11 | 0 |
| NONEMOTIONAL | 0 | 0 | 5 | 0 |
| UNCLEAR | 0 | 0 | 0 | 0 |

Agreement by target word: anxious 33% (n=15), panic 60% (n=15)

Disagreements (16):

- item_002 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: The government was most anxious that there be a respectable response.
- item_006 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: By this time Woodruff had accurately measured Pike as a man of great personal pride, a man who would fly into a towering rage if his integrity were questioned, and who would be anxious to avenge himself.
- item_011 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: I was anxious to hear about those dazzling days on the Great White Way.
- item_016 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: She seemed so anxious to go on the stage that some of her friends in the cocktail circuit set up a practical joke.
- item_019 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: After the tin market collapse in 1985, when the International Tin Council buffer stock ran out of funds, cocoa delegates are anxious to install safeguards in the cocoa market mechanism, they said.
- item_020 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: Carrington said, "I am of course anxious to help in any way I can, provided that both Greece and Turkey, and the other allies, wish me to do so."
- item_026 [panic] v1=EVERYDAY, v2=NONEMOTIONAL: The government is determined to ride out the latest sharp rise of the yen without taking panic measures because it expects the currency's appreciation to prove temporary, senior officials said.
- item_028 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: "One factor against a trade war may be that Washington is not anxious to push Nakasone into his grave," Sterling said.
- item_029 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: MITI, anxious to salvage the bilateral agreement, has been pressing chip makers to limit production in the hope that will boost domestic chip prices and reduce the incentive to export.
- item_030 [anxious] v1=EVERYDAY, v2=NONEMOTIONAL: A Mexican justice of the peace had issue a writ against Chavez for taking part in the "murder" of Manuel Gonzales so he and his father were anxious to be taken out of danger.
- item_032 [anxious] v1=CLINICAL, v2=EVERYDAY: Yet the highly anxious child suffered a tremendous disadvantage only in the unstructured school, and performed as well or better than average in the structured setting.
- item_036 [panic] v1=EVERYDAY, v2=NONEMOTIONAL: It could be argued that any fellowship which centers in residential neighborhoods is doomed to become an expression of the panic for stable identity among the middle classes.
- item_041 [panic] v1=CLINICAL, v2=EVERYDAY: The quake, which in Colombia measured between 6.5 and seven on the 12-point international Mercalli scale, caused panic among residents but no injuries were reported.
- item_043 [panic] v1=CLINICAL, v2=NONEMOTIONAL: "There was a wave of panic buying early in the morning as people tried to cover gaps and build long riyal positions," said one dealer.
- item_050 [panic] v1=CLINICAL, v2=EVERYDAY: Your propaganda and missstatements will not panic our board." Dart, in its previous letter, had alleged that Supermarkets General executives were seeking millions of dollar in severance and tax payments from Dart.
- item_052 [panic] v1=CLINICAL, v2=EVERYDAY: Later, she apologized for the long scratch across his face, tried to explain she couldn't help herself, that the panic arose in her unwanted.
