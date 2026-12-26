##### ​C6.2.341 RETAA, RETAB

##### C6.2.341 RETAA, RETAB

Return from subroutine, with pointer authentication

This instruction authenticates the address that is held in LR, using SP as the modifier and the specified key, and branches to the authenticated address.

Key A is used for `RETAA`. Key B is used for `RETAB`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication">Faulting on pointer authentication</a>.

The authenticated address is not written back to LR.

This instruction provides a hint that this is a subroutine return.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-6-The-Armv9-5-architecture-extension?lang=en#feat_feat_pauth_lr">FEAT_PAuth_LR</a> is implemented and PSTATE.PACM is 1, then `RETAA` and `RETAB` include a second modifier that is in X16.

###### Integer

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a91d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a91d" />

</div>

###### Encoding for the RETAA variant

Applies when `(M == '0')`

<div>

    RETAA

</div>

###### Encoding for the RETAB variant

Applies when `(M == '1')`

<div>

    RETAB

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
    let use_key_a : boolean = (M == ‘0’);
    let auth_then_branch : boolean = TRUE;

</div>

###### Operation

<div>

    var inst_type : GCSInstruction;
    var target : bits(64) = X{64}(30);
    let modifier : bits(64) = SP{64}();
    var modifier2 : bits(64);
    var use_modifier2 : boolean = FALSE;
    if IsFeatureImplemented(FEAT_PAuth_LR) && PSTATE.PACM == ‘1’ then
        modifier2 = X{64}(16);
        use_modifier2 = TRUE;
    end;
    if use_key_a then
        if use_modifier2 && IsFeatureImplemented(FEAT_PAuth_LR) then
            target = AuthIA2(target, modifier, modifier2, auth_then_branch);
        else
            target = AuthIA(target, modifier, auth_then_branch);
        end;
    else
        if use_modifier2 && IsFeatureImplemented(FEAT_PAuth_LR) then
            target = AuthIB2(target, modifier, modifier2, auth_then_branch);
        else
            target = AuthIB(target, modifier, auth_then_branch);
        end;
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
