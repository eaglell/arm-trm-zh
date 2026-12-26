##### ​C6.2.45 BLRAA, BLRAAZ, BLRAB,
BLRABZ

##### C6.2.45 BLRAA, BLRAAZ, BLRAB, BLRABZ

Branch with link to register, with pointer authentication

This instruction authenticates the address in the general-purpose register that is specified by `<Xn>`, using a modifier and the specified key, and calls a subroutine at the authenticated address, setting register X30 to PC+4.

The modifier is:

- In the general-purpose register or stack pointer that is specified by `<Xm|SP>`, for `BLRAA` and `BLRAB`.
- The value zero, for `BLRAAZ` and `BLRABZ`.

Key A is used for `BLRAA` and `BLRAAZ`. Key B is used for `BLRAB` and `BLRABZ`.

If the authentication passes, the PE continues execution at the target of the branch. For information on behavior if the authentication fails, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication">Faulting on pointer authentication</a>.

The authenticated address is not written back to the general-purpose register.

This instruction provides a hint that this is a subroutine call.

###### Integer

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ad5?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ad5" />

</div>

###### Encoding for the Key A, register modifier variant

Applies when `(Z == '1' && M == '0')`

<div>

    BLRAA  <Xn>, <Xm|SP>

</div>

###### Encoding for the Key A, zero modifier variant

Applies when `(Z == '0' && M == '0' && Rm == '11111')`

<div>

    BLRAAZ  <Xn>

</div>

###### Encoding for the Key B, register modifier variant

Applies when `(Z == '1' && M == '1')`

<div>

    BLRAB  <Xn>, <Xm|SP>

</div>

###### Encoding for the Key B, zero modifier variant

Applies when `(Z == '0' && M == '1' && Rm == '11111')`

<div>

    BLRABZ  <Xn>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let use_key_a : boolean = (M == ‘0’);
    let source_is_sp : boolean = Z == ‘1’ && m == 31;
    let auth_then_branch : boolean = TRUE;

</div>

###### Assembler Symbols

\<Xn\>  
<a href="" id="isa_blra_xnorxzr">​</a>

Is the 64-bit name of the general-purpose register holding the address to be branched to, encoded in the “Rn” field.

<!-- -->

\<Xm\|SP\>  
<a href="" id="isa_blra_xmsp_option">​</a>

Is the 64-bit name of the general-purpose source register or stack pointer holding the modifier, encoded in the “Rm” field.

###### Operation

<div>

    var target : bits(64) = X{64}(n);
    let modifier : bits(64) = if source_is_sp then SP{64}() else X{64}(m);
    if use_key_a then
        target = AuthIA(target, modifier, auth_then_branch);
    else
        target = AuthIB(target, modifier, auth_then_branch);
    end;
    if IsFeatureImplemented(FEAT_GCS) && GCSPCREnabled(PSTATE.EL) then
        AddGCSRecord(PC64() + 4);
    end;
    // Value in BTypeNext will be used to set PSTATE.BTYPE
    BTypeNext = ‘10’;
    X{64}(30) = PC64() + 4;
    let branch_conditional : boolean = FALSE;
    BranchTo{64}(target, BranchType_INDCALL, branch_conditional);

</div>
