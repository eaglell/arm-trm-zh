##### ​0x0079, BR_RETURN_SPEC,
Branch speculatively executed, procedure return

##### `0x0079`, BR_RETURN_SPEC, Branch speculatively executed, procedure return

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> procedure return instruction.

Operations due to the following instructions are counted as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> procedure return instructions:

- For AArch32 state, the following instructions:
  - `BX R14`.
  - `MOV PC, LR`.
  - `POP {..., PC}`.
  - `LDR PC, [SP], #offset`.
- For AArch64 state, the following instructions:
  - `RET`.
  - If FEAT_PAuth is implemented, `RETAA` and `RETAB`.
  - If FEAT_PAuth_LR is implemented, `RETAASPPC`, `RETABSPPC`, `RETAASPPCR`, and `RETABSPPCR`.

> #### Note
>
> The counter counts only the listed instructions as procedure returns. For example, it does not count the following AArch32 instructions as procedure return instructions:
>
> - `BX R0`, because Rm != R14.
> - `MOV PC, R0`, because Rm != R14.
> - `LDM SP, {..., PC}`, because writeback is not specified.
> - `LDR PC, [SP, #offset]`, because this specifies the wrong addressing mode.

When FEAT_PMUv3p8 is not implemented, this is an <span class="small">IMPLEMENTATION DEFINED</span> event.
