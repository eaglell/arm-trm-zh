##### ​F5.1.39 CPS, CPSID, CPSIE

##### F5.1.39 CPS, CPSID, CPSIE

Change PE State changes one or more of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.{A, I, F} interrupt mask bits and, optionally, the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.M mode field, without changing any other <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a> bits.

`CPS` is treated as `NOP` if executed in User mode unless it is defined as being <span class="small">CONSTRAINED UNPREDICTABLE</span> elsewhere in this section.

The PE checks whether the value being written to PSTATE.M is legal. See <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-3-Illegal-changes-to-PSTATE-M?lang=en#chddfige" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE/-G1-11-3-Illegal-changes-to-PSTATE-M?lang=en#chddfige">Illegal changes to PSTATE.M</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-39-CPS--CPSID--CPSIE?lang=en#isa_cps_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-39-CPS--CPSID--CPSIE?lang=en#isa_cps_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-39-CPS--CPSID--CPSIE?lang=en#isa_cps_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-39-CPS--CPSID--CPSIE?lang=en#isa_cps_iclass_t1">T1</a> and <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-39-CPS--CPSID--CPSIE?lang=en#isa_cps_iclass_t2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F5-T32-and-A32-Base-Instruction-Set-Instruction-Descriptions/-F5-1-Alphabetical-list-of-T32-and-A32-base-instruction-set-instructions/-F5-1-39-CPS--CPSID--CPSIE?lang=en#isa_cps_iclass_t2">T2</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae6d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae6d" />

</div>

###### Encoding for the Change mode variant

Applies when `(imod == '00' && M == '1')`

<div>

    CPS{<q>}  #<mode> // (Cannot be conditional)

</div>

###### Encoding for the Interrupt disable variant

Applies when `(imod == '11' && M == '0')`

<div>

    CPSID{<q>}  <iflags> // (Cannot be conditional)

</div>

###### Encoding for the Interrupt disable and change mode variant

Applies when `(imod == '11' && M == '1')`

<div>

    CPSID{<q>}  <iflags> , #<mode> // (Cannot be conditional)

</div>

###### Encoding for the Interrupt enable variant

Applies when `(imod == '10' && M == '0')`

<div>

    CPSIE{<q>}  <iflags> // (Cannot be conditional)

</div>

###### Encoding for the Interrupt enable and change mode variant

Applies when `(imod == '10' && M == '1')`

<div>

    CPSIE{<q>}  <iflags> , #<mode> // (Cannot be conditional)

</div>

###### Decode for all variants of this encoding

<div>

    if mode != ‘00000’ && M == ‘0’ then UnpredictableProcedure(); end;
    if (imod[1] == ‘1’ && A::I::F == ‘000’) || (imod[1] == ‘0’ && A::I::F != ‘000’) then
        UnpredictableProcedure();
    end;
    let enable : boolean = (imod == ‘10’);
    let disable : boolean = (imod == ‘11’);
    let changemode : boolean = (M == ‘1’);
    let pemode : bits(5) = mode;
    let affectA : boolean = (A == ‘1’);
    let affectI : boolean = (I == ‘1’);
    let affectF : boolean = (F == ‘1’);
    if (imod == ‘00’ && M == ‘0’) || imod == ‘01’ then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `imod == '01'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

If `imod == '00' && M == '0'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

If `mode != '00000' && M == '0'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes with the additional decode: changemode = TRUE.

- The instruction executes as described, and the value specified by mode is ignored. There are no additional side-effects.

If `imod<1> == '1' && A:I:F == '000'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction behaves as if imod\<1\> == `'0'`.

- The instruction behaves as if A:I:F has an <span class="small">UNKNOWN</span> nonzero value.

If `imod<1> == '0' && A:I:F != '000'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction behaves as if imod\<1\> == `'1'`.

- The instruction behaves as if A:I:F == `'000'`.

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bbe?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bbe" />

</div>

###### Encoding for the Interrupt disable variant

Applies when `(im == '1')`

<div>

    CPSID{<q>}  <iflags> // (Not permitted in IT block)

</div>

###### Encoding for the Interrupt enable variant

Applies when `(im == '0')`

<div>

    CPSIE{<q>}  <iflags> // (Not permitted in IT block)

</div>

###### Decode for all variants of this encoding

<div>

    if A::I::F == ‘000’ then UnpredictableProcedure(); end;
    let enable : boolean = (im == ‘0’);
    let disable : boolean = (im == ‘1’);
    let changemode : boolean = FALSE;
    let affectA : boolean = (A == ‘1’);
    let affectI : boolean = (I == ‘1’);
    let affectF : boolean = (F == ‘1’);
    let pemode : bits(5) = ARBITRARY : bits(5);
    if InITBlock() then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `A:I:F == '000'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

###### T2

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7af?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7af" />

</div>

###### Encoding for the Change mode variant

Applies when `(imod == '00' && M == '1')`

<div>

    CPS{<q>}  #<mode> // (Not permitted in IT block)

</div>

###### Encoding for the Interrupt disable variant

Applies when `(imod == '11' && M == '0')`

<div>

    CPSID.W  <iflags> // (Not permitted in IT block)

</div>

###### Encoding for the Interrupt disable and change mode variant

Applies when `(imod == '11' && M == '1')`

<div>

    CPSID{<q>}  <iflags>, #<mode> // (Not permitted in IT block)

</div>

###### Encoding for the Interrupt enable variant

Applies when `(imod == '10' && M == '0')`

<div>

    CPSIE.W  <iflags> // (Not permitted in IT block)

</div>

###### Encoding for the Interrupt enable and change mode variant

Applies when `(imod == '10' && M == '1')`

<div>

    CPSIE{<q>}  <iflags>, #<mode> // (Not permitted in IT block)

</div>

###### Decode for all variants of this encoding

<div>

    if imod == ‘00’ && M == ‘0’ then See(“Hint instructions”); end;
    if mode != ‘00000’ && M == ‘0’ then UnpredictableProcedure(); end;
    if (imod[1] == ‘1’ && A::I::F == ‘000’) || (imod[1] == ‘0’ && A::I::F != ‘000’) then
        UnpredictableProcedure();
    end;
    let enable : boolean = (imod == ‘10’);
    let disable : boolean = (imod == ‘11’);
    let changemode : boolean = (M == ‘1’);
    let pemode : bits(5) = mode;
    let affectA : boolean = (A == ‘1’);
    let affectI : boolean = (I == ‘1’);
    let affectF : boolean = (F == ‘1’);
    if imod == ‘01’ || InITBlock() then UnpredictableProcedure(); end;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `imod == '01'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

If `mode != '00000' && M == '0'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction executes with the additional decode: changemode = TRUE.

- The instruction executes as described, and the value specified by mode is ignored. There are no additional side-effects.

If `imod<1> == '1' && A:I:F == '000'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction behaves as if imod\<1\> == `'0'`.

- The instruction behaves as if A:I:F has an <span class="small">UNKNOWN</span> nonzero value.

If `imod<1> == '0' && A:I:F != '000'`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as `NOP`.

- The instruction behaves as if imod\<1\> == `'1'`.

- The instruction behaves as if A:I:F == `'000'`.

Hint instructions: In encoding T2, if the `imod` field is `'00'` and the `M` bit is `'0'`, a hint instruction is encoded. To determine which hint instruction, see <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-16-Branches-and-miscellaneous-control?lang=en#t32_encoding_index_bcrtrl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F3-T32-Instruction-Set-Encoding/-F3-1-T32-instruction-set-encoding/-F3-1-16-Branches-and-miscellaneous-control?lang=en#t32_encoding_index_bcrtrl">Branches and miscellaneous control</a>.

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<q\>  
<a href="" id="isa_cps_qw_option">​</a> <a href="" id="isa_cps_qn_option">​</a>

See <a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F1-About-the-T32-and-A32-Instruction-Descriptions/-F1-2-Standard-assembler-syntax-fields?lang=en#babbefhf">Standard assembler syntax fields</a>.

<!-- -->

\<mode\>  
<a href="" id="isa_cps_mode__2">​</a>

Is the number of the mode to change to, in the range 0 to 31, encoded in the “mode” field.

<!-- -->

\<iflags\>  
<a href="" id="isa_cps_a_i_f">​</a>

Is a sequence of one or more of the following, specifying which interrupt mask bits are affected:

a  
Sets the A bit in the instruction, causing the specified effect on <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.A, the SError exception mask bit.

i  
Sets the I bit in the instruction, causing the specified effect on <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.I, the IRQ interrupt mask bit.

f  
Sets the F bit in the instruction, causing the specified effect on <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-11-Process-state--PSTATE?lang=en#chdedfdc">PSTATE</a>.F, the FIQ interrupt mask bit.

###### Operation

<div>

    if CurrentInstrSet() == InstrSet_A32 then
        EncodingSpecificOperations();
        if PSTATE.EL != EL0 then
            if enable then
                if affectA then PSTATE.A = ‘0’; end;
                if affectI then PSTATE.I = ‘0’; end;
                if affectF then PSTATE.F = ‘0’; end;
            end;
            if disable then
                if affectA then PSTATE.A = ‘1’; end;
                if affectI then PSTATE.I = ‘1’; end;
                if affectF then PSTATE.F = ‘1’; end;
            end;
            if changemode then
                // AArch32_WriteModeByInstr() sets PSTATE.IL to 1 if this is an illegal mode change.
                AArch32_WriteModeByInstr(pemode);
            end;
        end;
    else
        EncodingSpecificOperations();
        if PSTATE.EL != EL0 then
            if enable then
                if affectA then PSTATE.A = ‘0’; end;
                if affectI then PSTATE.I = ‘0’; end;
                if affectF then PSTATE.F = ‘0’; end;
            end;
            if disable then
                if affectA then PSTATE.A = ‘1’; end;
                if affectI then PSTATE.I = ‘1’; end;
                if affectF then PSTATE.F = ‘1’; end;
            end;
            if changemode then
                // AArch32_WriteModeByInstr() sets PSTATE.IL to 1 if this is an illegal mode change.
                AArch32_WriteModeByInstr(pemode);
            end;
        end;
    end;

</div>
