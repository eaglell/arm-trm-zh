##### ​G2.7.2 Breakpoint instruction in the T32
and A32 instruction sets

##### G2.7.2 Breakpoint instruction in the T32 and A32 instruction sets

The breakpoint instruction, in both instruction sets, is:

- `BKPT #<immediate>`

For details of the instruction encoding, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-24-BKPT?lang=en#isa_bkpt">BKPT</a>.

###### G2.7.2.1 About whether the BKPT instruction is conditional

In the T32 instruction set, `BKPT` instructions are always unconditional.

In the A32 instruction set:

- If the Condition code field is AL, the `BKPT` instruction is unconditional.

- If the Condition code field is anything other than AL, behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and is one of the following:

  - The instruction is <span class="small">UNDEFINED</span>.

  - The instruction is treated as a `NOP` instruction.

  - The instruction is executed unconditionally.

  - The instruction is executed conditionally.
