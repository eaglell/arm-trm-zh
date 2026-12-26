##### ​C6.2.28
AUTIASPPCR

##### C6.2.28 AUTIASPPCR

Authenticate return address using key A, using a register

This instruction authenticates an instruction address, using two modifiers and key A.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication">Faulting on pointer authentication</a>.

The address is in X30.

The first modifier is in SP.

The second modifier is in the general-purpose register that is specified by `<Xn>`.

###### Integer

###### (FEAT_PAuth_LR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afb4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afb4" />

</div>

###### Encoding

<div>

    AUTIASPPCR  <Xn>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = 30;
    let n : integer = UInt(Rn);
    let auth_combined : boolean = FALSE;

</div>

###### Assembler Symbols

\<Xn\>  
<a href="" id="isa_autiasppcr_xnorxzr__11">​</a>

Is the 64-bit name of the general-purpose source register, encoded in the “Rn” field.

###### Operation

<div>

    X{64}(d) = AuthIA2(X{64}(d), SP{64}(), X{64}(n), auth_combined);

</div>
