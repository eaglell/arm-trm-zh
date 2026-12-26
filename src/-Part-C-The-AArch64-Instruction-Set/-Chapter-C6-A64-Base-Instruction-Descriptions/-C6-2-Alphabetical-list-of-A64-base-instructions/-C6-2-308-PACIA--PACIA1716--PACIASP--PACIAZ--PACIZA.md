##### ​C6.2.308 PACIA, PACIA1716, PACIASP, PACIAZ,
PACIZA

##### C6.2.308 PACIA, PACIA1716, PACIASP, PACIAZ, PACIZA

Pointer Authentication Code for instruction address, using key A

This instruction calculates and inserts a Pointer Authentication Code for an instruction address, using a modifier and key A.

The address is:

- In the general-purpose register that is specified by `<Xd>` for `PACIA` and `PACIZA`.
- In X17, for `PACIA1716`.
- In X30, for `PACIASP` and `PACIAZ`.

The modifier is:

- In the general-purpose register or stack pointer that is specified by `<Xn|SP>` for `PACIA`.
- The value zero, for `PACIZA` and `PACIAZ`.
- In X16, for `PACIA1716`.
- In SP, for `PACIASP`.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented and PSTATE.PACM is 1, then `PACIA1716` and `PACIASP` include a second modifier that is:

- In X15, for `PACIA1716`.
- The value of PC, for `PACIASP`.

A `PACIASP` instruction has an implicit `BTI` instruction. The implicit `BTI` instruction of a `PACIASP` instruction is always compatible with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.BTYPE == `'01'` and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.BTYPE == `'10'`. Controls in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a> configure whether the implicit `BTI` instruction of a `PACIASP` instruction is compatible with <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.BTYPE == `'11'`. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_btype" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-4-Memory-access-control/-D8-4-5-Effect-of-PSTATE-on-access-permission?lang=en#mdsec_pstate_btype">PSTATE.BTYPE</a>.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia_iclass_integer" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia_iclass_integer">Integer</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia_iclass_system" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-308-PACIA--PACIA1716--PACIASP--PACIAZ--PACIZA?lang=en#isa_pacia_iclass_system">System</a>

###### Integer

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac27?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac27" />

</div>

###### Encoding for the PACIA variant

Applies when `(Z == '0')`

<div>

    PACIA  <Xd>, <Xn|SP>

</div>

###### Encoding for the PACIZA variant

Applies when `(Z == '1' && Rn == '11111')`

<div>

    PACIZA  <Xd>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    var source_is_sp : boolean = FALSE;
    let pacia1716 : boolean = FALSE;
    if Z == ‘0’ then // PACIA
        if n == 31 then source_is_sp = TRUE; end;
    else // PACIZA
        if n != 31 then EndOfDecode(Decode_UNDEF); end;
    end;

</div>

###### System

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aef3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aef3" />

</div>

###### Encoding for the PACIA1716 variant

Applies when `(CRm == '0001' && op2 == '000')`

<div>

    PACIA1716

</div>

###### Encoding for the PACIASP variant

Applies when `(CRm == '0011' && op2 == '001')`

<div>

    PACIASP

</div>

###### Encoding for the PACIAZ variant

Applies when `(CRm == '0011' && op2 == '000')`

<div>

    PACIAZ

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_NOP); end;
    var d : integer;
    var n : integer;
    var source_is_sp : boolean = FALSE;
    var pacia1716 : boolean = FALSE;
    case CRm::op2 of
        when ‘0011 000’ => // PACIAZ
            d = 30;
            n = 31;
        when ‘0011 001’ => // PACIASP
            d = 30;
            source_is_sp = TRUE;
            if IsFeatureImplemented(FEAT_BTI) then
                // Check for branch target compatibility between PSTATE.BTYPE
                // and implicit branch target of PACIASP instruction.
                let pacinst : PACInstType = PACIxSP;
                SetBTypeCompatible(BTypeCompatible_PAC(pacinst));
            end;
        when ‘0001 000’ => // PACIA1716
            d = 17;
            n = 16;
            pacia1716 = TRUE;
    end;

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_pacia_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_pacia_xnsp_option__7">​</a>

Is the 64-bit name of the general-purpose source register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    if source_is_sp then
        if IsFeatureImplemented(FEAT_PAuth_LR) && PSTATE.PACM == ‘1’ then
            X{64}(d) = AddPACIA2(X{64}(d), SP{64}(), PC64());
        else
            X{64}(d) = AddPACIA(X{64}(d), SP{64}());
        end;
    else
        if IsFeatureImplemented(FEAT_PAuth_LR) && PSTATE.PACM == ‘1’ && pacia1716 then
            X{64}(d) = AddPACIA2(X{64}(d), X{64}(n), X{64}(15));
        else
            X{64}(d) = AddPACIA(X{64}(d), X{64}(n));
        end;
    end;

</div>
