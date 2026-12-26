##### ​0x8072,
SVE_PLOOP_ELTS_SPEC, Operation speculatively executed, SVE predicate
loop elements

##### `0x8072`, SVE_PLOOP_ELTS_SPEC, Operation speculatively executed, SVE predicate loop elements

The counter counts each <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D14-PMU-Event-Descriptions/-D14-1-Definitions/-D14-1-1-Definition-of-terms?lang=en#cacijece">speculatively executed</a> loop predicate generation operation due to any of the following instructions:

- SVE: WHILELE (predicate), WHILELO (predicate), WHILELS (predicate), or WHILELT (predicate).
- SVE2: WHILEGE, WHILEGT, WHILEHI, WHILEHS, WHILELE, WHILELO, WHILELS, or WHILELT.

The counter increments by (128 ÷ CSIZE).

> #### Note
>
> Multiplying the counter value by (VL ÷ 128) determines the number of vector elements speculatively processed by while loops.
