##### ​F5.1.258 TBB, TBH

##### F5.1.258 TBB, TBH

Table Branch Byte or Halfword causes a PC-relative forward branch using a table of single byte or halfword offsets. A base register provides a pointer to the table, and a second register supplies an index into the table. The branch length is twice the value returned from the table.

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad0d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad0d" />

</div>

###### Encoding for the Byte variant

Applies when `(H == '0')`

<div>

    TBB{<c>}{<q>}  [<Rn>, <Rm>] // (Outside or last in IT block)

</div>

###### Encoding for the Halfword variant

Applies when `(H == '1')`

<div>

    TBH{<c>}{<q>}  [<Rn>, <Rm>, LSL #1] // (Outside or last in IT block)

</div>

###### Decode for all variants of this encoding

<div>

    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let is_tbh : boolean = (H == ‘1’);
    // Armv8-A removes UNPREDICTABLE for R13
    if m == 15 then UnpredictableProcedure(); end;
    if InITBlock() && !LastInITBlock() then UnpredictableProcedure(); end;

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<c\>  
<a href="" id="isa_tbb_al_option__4">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<q\>  
<a href="" id="isa_tbb_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<Rn\>  
<a href="" id="isa_tbb_rn__41">​</a>

Is the general-purpose base register holding the address of the table of branch lengths, encoded in the “Rn” field. The PC can be used. If it is, the table immediately follows this instruction.

<!-- -->

\<Rm\>  
<a href="" id="isa_tbb_rm__23">​</a>

For the “Byte” variant: is the general-purpose index register, encoded in the “Rm” field. This register contains an integer pointing to a single byte in the table. The offset in the table is the value of the index.

<a href="" id="isa_tbb_rm__22">​</a>

For the “Halfword” variant: is the general-purpose index register, encoded in the “Rm” field. This register contains an integer pointing to a halfword in the table. The offset in the table is twice the value of the index.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations();
        var halfwords : integer;
        if is_tbh then
            halfwords = UInt(MemU{16}(R(n)+LSL(R(m), 1)));
        else
            halfwords = UInt(MemU{8}(R(n)+R(m)));
        end;
        BranchWritePC(PC32() + 2*halfwords, BranchType_INDIR);
    end;

</div>
