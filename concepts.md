# Six transformer takeaways

1. An encoder such as BERT uses both left and right context to represent each input token.
2. Masked-token training supports filling blanks, and an added classifier can label an entire sentence.
3. A decoder such as GPT-2 masks future tokens and learns to predict the next token.
4. During generation it extends the prefix one token at a time, so a fluent continuation can still be false.
5. RNNs propagate hidden states sequentially, while transformers can train on many positions in parallel.
6. Attention links distant positions directly, though full attention has quadratic cost in sequence length.

The demo uses four synthetic token vectors of width eight. Each head uses four projected dimensions and divides by the square root of four. Distinct slices of the projection matrices give the two heads independent parameters. The heatmap shows sine and cosine pairs at decreasing frequencies. These give the model position information that attention alone lacks.
