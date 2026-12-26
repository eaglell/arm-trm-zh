##### ​C6.2.27
AUTIASPPC

##### C6.2.27 AUTIASPPC

Authenticate return address using key A, using an immediate offset

This instruction authenticates an instruction address, using two modifiers and key A.

If the authentication passes, the upper bits of the address are restored to enable subsequent use of the address. For information on behavior if the authentication fails, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-10-Pointer-authentication/-D8-10-5-Faulting-on-pointer-authentication?lang=en#mdsec_faulting_on_pointer_authentication">Faulting on pointer authentication</a>.

The address is in X30.

The first modifier is in SP.

The second modifier is the address of a program label.

###### Integer

###### (FEAT_PAuth_LR)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a517?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a517" />

</div>

###### Encoding

<div>

    AUTIASPPC  <label>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth_LR) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = 30;
    let offset : bits(64) = ZeroExtend{64}(imm16::‘00’);
    let auth_combined : boolean = FALSE;

</div>

###### Assembler Symbols

\<label\>  
<a href="" id="isa_autiasppc_imm_imm16_offset">​</a>

Is the program label whose address is to be calculated. Its negative offset from the address of this instruction, a multiple of 4 in the range -262140 to 0, is encoded as an unsigned value in the “imm16” field as \<label\>/4.

###### Operation

<div>

    let pac_addr : bits(64) = PC64() - offset;
    X{64}(d) = AuthIA2(X{64}(d), SP{64}(), pac_addr, auth_combined);

</div>
