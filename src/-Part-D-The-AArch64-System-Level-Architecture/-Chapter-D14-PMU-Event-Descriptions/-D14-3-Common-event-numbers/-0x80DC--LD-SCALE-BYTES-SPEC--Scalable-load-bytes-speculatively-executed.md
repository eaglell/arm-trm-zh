##### ​0x80DC,
LD_SCALE_BYTES_SPEC, Scalable load bytes speculatively executed

##### `0x80DC`, LD_SCALE_BYTES_SPEC, Scalable load bytes speculatively executed

The counter counts each speculatively read byte due to any of:

- An SVE vector load instruction other than a replicating `LD1R`, `LD1RQ`, or `LD1RO` instruction.
- An SME vector load instruction.

For each instruction, the counter is incremented by (16 ÷ (CSIZE ÷ MSIZE)), multiplied by the number of transferred vector registers.
