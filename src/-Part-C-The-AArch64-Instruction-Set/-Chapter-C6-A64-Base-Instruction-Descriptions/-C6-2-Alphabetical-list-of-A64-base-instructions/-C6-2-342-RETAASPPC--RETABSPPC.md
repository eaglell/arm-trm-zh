##### ​C6.2.342
RETAASPPC, RETABSPPC

##### C6.2.342 RETAASPPC, RETABSPPC

Return from subroutine, with enhanced pointer authentication using an immediate offset

This instruction authenticates the address that is held in LR, using SP as the first modifier, the specified immediate subtracted from PC as the second modifier, and the specified key, and branches to the authenticated address.

Key A is used for `RETAASPPC`. Key B is used for `RETABSPPC`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication">Faulting on pointer authentication</a>.

The authenticated address is not written back to LR.

This instruction provides a hint that this is a subroutine return.

###### Integer

###### (FEAT_PAuth_LR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aca1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aca1" />

</div>

###### Encoding for the RETAASPPC variant

Applies when `(opc == '000')`

<div>

    RETAASPPC  <label>

</div>

###### Encoding for the RETABSPPC variant

Applies when `(opc == '001')`

<div>

    RETABSPPC  <label>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;
    let use_key_a : boolean = opc[0] == ‘0’;
    let offset : bits(64) = ZeroExtend{64}(imm16::‘00’);
    let auth_then_branch : boolean = TRUE;

</div>

###### Assembler Symbols

\<label\>  
<a href="" id="isa_retasppc_imm_imm16_offset">​</a>

Is the program label whose address is to be calculated. Its negative offset from the address of this instruction, a multiple of 4 in the range -262140 to 0, is encoded as an unsigned value in the “imm16” field as \<label\>/4.

###### Operation

<div>

    var inst_type : GCSInstruction;
    var target : bits(64) = X{64}(30);
    let modifier : bits(64) = SP{64}();
    let modifier2 : bits(64) = PC64() - offset;
    if use_key_a then
        target = AuthIA2(target, modifier, modifier2, auth_then_branch);
    else
        target = AuthIB2(target, modifier, modifier2, auth_then_branch);
    end;
    if IsFeatureImplemented(FEAT_GCS) && GCSPCREnabled(PSTATE.EL) then
        inst_type = if use_key_a then GCSInstType_PRETAA else GCSInstType_PRETAB;
        target = LoadCheckGCSRecord(target, inst_type);
        SetCurrentGCSPointer(GetCurrentGCSPointer() + 8);
    end;
    // Value in BTypeNext will be used to set PSTATE.BTYPE
    BTypeNext = ‘00’;
    let branch_conditional : boolean = FALSE;
    BranchTo{64}(target, BranchType_RET, branch_conditional);

</div>
