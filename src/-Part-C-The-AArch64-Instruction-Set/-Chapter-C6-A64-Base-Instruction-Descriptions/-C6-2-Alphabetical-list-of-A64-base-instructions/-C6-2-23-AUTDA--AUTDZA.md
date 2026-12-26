##### ​C6.2.23 AUTDA, AUTDZA

##### C6.2.23 AUTDA, AUTDZA

Authenticate data address, using key A

This instruction authenticates a data address, using a modifier and key A.

The address is in the general-purpose register that is specified by `<Xd>`.

The modifier is:

- In the general-purpose register or stack pointer that is specified by `<Xn|SP>`, for `AUTDA`.
- The value zero, for `AUTDZA`.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication">Faulting on pointer authentication</a>.

###### Integer

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9b6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9b6" />

</div>

###### Encoding for the AUTDA variant

Applies when `(Z == '0')`

<div>

    AUTDA  <Xd>, <Xn|SP>

</div>

###### Encoding for the AUTDZA variant

Applies when `(Z == '1' && Rn == '11111')`

<div>

    AUTDZA  <Xd>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
    let auth_combined : boolean = FALSE;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let source_is_sp : boolean = Z == ‘0’ && n == 31;

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_autda_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_autda_xnsp_option__7">​</a>

Is the 64-bit name of the general-purpose source register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    if source_is_sp then
        X{64}(d) = AuthDA(X{64}(d), SP{64}(), auth_combined);
    else
        X{64}(d) = AuthDA(X{64}(d), X{64}(n), auth_combined);
    end;

</div>
