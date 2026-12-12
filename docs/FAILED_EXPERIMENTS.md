# Failed experiments

V19, V20, and V21 have notebooks and saved result archives in the private bundle.

V19 changed nine test rows under the vote policy and five under the selected policy. Its saved validation table shows the V11 CatBoost reference at Macro-F1 0.89535, but this is not the same as the reported Stepik score 0.88096.

V20 evaluated conservative changes with nested selection. Its `answer.csv` and `answer_V10.csv` have the same SHA256: `581d85ebaafc1c4c65b41c0c05a9af4d8bff27a0410d7e474254cf80c193f6ad`. The saved `answer_changes.csv` is empty.

V21 used `ai-forever/ruRoberta-large`, two training stages, and hard negatives. Services were frozen to V10. The candidate-before-guard validation Macro-F1 was 0.61824, compared with the V10 baseline 0.88113. No category was accepted, and the final answer is byte-identical to V10.

The reported outcomes are retained as historical claims in the experiment registry and are not expanded into causal explanations.
