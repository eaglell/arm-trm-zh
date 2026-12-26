##### ​F1.7.2 Fixed values in AArch32 instruction
and System register descriptions

##### F1.7.2 Fixed values in AArch32 instruction and System register descriptions

This section summarizes the terms used to describe fixed values in AArch64 register and instruction descriptions. The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a> gives full descriptions of these terms, and each entry in this section includes a link to the corresponding <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a> entry.

> #### Note
>
> In register descriptions, the meaning of some bits depends on the PE state. This affects the definitions of <span class="small">RES0</span> and <span class="small">RES1</span>, as shown in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a>.

The following terms are used to describe bits or fields with fixed values:

RAZ  
Read-As-Zero. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babbdfbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babbdfbe">Read-As-Zero (RAZ)</a>.

In diagrams, a RAZ bit can be shown as 0.

(0), RES0  
Reserved, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babhdfce" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babhdfce">Should-Be-Zero (SBZ)</a> or <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbahedde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbahedde"><span class="small">RES0</span></a>.

In instruction encoding diagrams, and sometimes in other descriptions, `(0)` indicates an SBZ bit. If the bit is set to 1, behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and must be one of the following:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction is treated as a `NOP`.

- The instruction executes as if the value of the bit was 0.

- Any destination registers of the instruction become <span class="small">UNKNOWN</span>.

This notation can be expanded for fields, so a three-bit field can be shown as either `(0)(0)(0)` or as `(000)`.

In register diagrams, but not in the A64 encoding and instruction descriptions, bits or fields can be shown as <span class="small">RES0</span>. For more information, see the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a> definition of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbahedde" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbahedde"><span class="small">RES0</span></a>.

> #### Note
>
> Some of the System instruction descriptions in this chapter are based on the *field description* of the input value for the instruction. These are register descriptions and therefore can include <span class="small">RES0</span> fields,

The `(0)` and <span class="small">RES0</span> descriptions can be applied to bits or bit fields that are read-only, or are write-only. The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a> definitions cover these cases.

RAO  
Read-As-One. See <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babeajdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babeajdc">Read-As-One (RAO)</a>.

In diagrams, a RAO bit can be shown as 1.

(1), RES1  
Reserved, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdggih" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#babdggih">Should-Be-One (SBO)</a> or <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbadihjb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbadihjb"><span class="small">RES1</span></a>.

In instruction encoding diagrams, and sometimes in other descriptions, `(1)` indicates an SBO bit. If the bit is set to 0, behavior is <span class="small">CONSTRAINED UNPREDICTABLE</span>, and must be one of the following:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction is treated as a `NOP`.

- The instruction executes as if the value of the bit was 1.

- Any destination registers of the instruction become <span class="small">UNKNOWN</span>.

This notation can be expanded for fields, so a three-bit field can be shown as either `(1)(1)(1)` or as `(111)`.

In register diagrams, but not in the A64 encoding and instruction descriptions, bits or fields can be shown as <span class="small">RES1</span>. For more information, see the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a> definition of *<a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbadihjb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#cbadihjb"><span class="small">RES1</span></a>*.

> #### Note
>
> Some of the System instruction descriptions in this chapter are based on the *field description* of the input value for the instruction. These are register descriptions and therefore can include <span class="small">RES1</span> fields.

The `(1)` and <span class="small">RES1</span> descriptions can be applied to bits or bit fields that are read-only, or are write-only. The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a> definitions cover these cases.

> #### Note
>
> In register diagrams, (0) is a synonym for <span class="small">RES0</span>, and (1) is a synonym for <span class="small">RES1</span>, where <span class="small">RES0</span> and <span class="small">RES1</span> are defined in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#part_glossary">Glossary</a>. However, when used in an instruction encoding diagram, (0) and (1) have the narrower definition that behavior is <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> if either:
>
> - A bit marked as (0) has the value 1.
>
> - A bit marked as (1) has the value 0.
