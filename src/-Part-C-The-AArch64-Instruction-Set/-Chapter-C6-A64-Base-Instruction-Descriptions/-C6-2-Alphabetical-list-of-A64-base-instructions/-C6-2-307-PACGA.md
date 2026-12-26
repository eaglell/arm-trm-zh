##### ​C6.2.307 PACGA

##### C6.2.307 PACGA

Pointer Authentication Code, using generic key

This instruction calculates the Pointer Authentication Code for a 64-bit value in the first source register, using a modifier in the second source register, and the generic key. The calculated Pointer Authentication Code is written to the most significant 32 bits of the destination register, and the least significant 32 bits of the destination register are set to zero.

###### Integer

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0e3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0e3" />

</div>

###### Encoding

<div>

    PACGA  <Xd>, <Xn>, <Xm|SP>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let source_is_sp : boolean = m == 31;

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_pacga_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_pacga_xnorxzr__12">​</a>

Is the 64-bit name of the first general-purpose source register, encoded in the “Rn” field.

<!-- -->

\<Xm\|SP\>  
<a href="" id="isa_pacga_xmsp_option__2">​</a>

Is the 64-bit name of the second general-purpose source register or stack pointer, encoded in the “Rm” field.

###### Operation

<div>

    if source_is_sp then
        X{64}(d) = AddPACGA(X{64}(n), SP{64}());
    else
        X{64}(d) = AddPACGA(X{64}(n), X{64}(m));
    end;

</div>
