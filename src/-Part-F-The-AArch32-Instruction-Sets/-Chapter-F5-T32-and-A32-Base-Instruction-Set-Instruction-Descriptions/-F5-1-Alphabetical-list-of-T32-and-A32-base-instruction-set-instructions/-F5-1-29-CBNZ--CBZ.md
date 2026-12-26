##### ​F5.1.29 CBNZ,
CBZ

##### F5.1.29 CBNZ, CBZ

Compare and Branch on Nonzero or Zero

Compare and Branch on Nonzero and Compare and Branch on Zero compare the value in a register with zero, and conditionally branch forward a constant value. They do not affect the condition flags.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa20?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa20" />

</div>

###### Encoding for the CBNZ variant

Applies when `(op == '1')`

<div>

    CBNZ{<q>}  <Rn>, <label>

</div>

###### Encoding for the CBZ variant

Applies when `(op == '0')`

<div>

    CBZ{<q>}  <Rn>, <label>

</div>

###### Decode for all variants of this encoding

<div>

    let n : integer = UInt(Rn);
    let imm32 : bits(32) = ZeroExtend{32}(i::imm5::‘0’);
    let nonzero : boolean = (op == ‘1’);
    if InITBlock() then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<q\>  
<a href="" id="isa_cbnz_a32_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_cbnz_a32_rn__40">​</a>

Is the general-purpose register to be tested, encoded in the “Rn” field.

<!-- -->

\<label\>  
<a href="" id="isa_cbnz_a32_i_imm5">​</a>

Is the program label to be conditionally branched to. Its offset from the PC, a multiple of 2 and in the range 0 to 126, is encoded as “i:imm5” times 2.

###### Operation

<div>

    EncodingSpecificOperations();
    if nonzero != IsZero(R(n)) then
        CBWritePC(PC32() + imm32);
    end;

</div>
