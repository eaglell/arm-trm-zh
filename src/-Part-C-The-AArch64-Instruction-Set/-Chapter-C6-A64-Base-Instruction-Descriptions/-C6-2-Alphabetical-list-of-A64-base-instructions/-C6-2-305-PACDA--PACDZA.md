##### ​C6.2.305 PACDA, PACDZA

##### C6.2.305 PACDA, PACDZA

Pointer Authentication Code for data address, using key A

This instruction calculates and inserts a Pointer Authentication Code for a data address, using a modifier and key A.

The address is in the general-purpose register that is specified by `<Xd>`.

The modifier is:

- In the general-purpose register or stack pointer that is specified by `<Xn|SP>` for `PACDA`.
- The value zero, for `PACDZA`.

###### Integer

###### (FEAT_PAuth)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a146?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a146" />

</div>

###### Encoding for the PACDA variant

Applies when `(Z == '0')`

<div>

    PACDA  <Xd>, <Xn|SP>

</div>

###### Encoding for the PACDZA variant

Applies when `(Z == '1' && Rn == '11111')`

<div>

    PACDZA  <Xd>

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_PAuth) then EndOfDecode(Decode_UNDEF); end;
    var source_is_sp : boolean = FALSE;
    let d : integer = UInt(Rd);
    let n : integer = UInt(Rn);
    if Z == ‘0’ then // PACDA
        if n == 31 then source_is_sp = TRUE; end;
    else // PACDZA
        if n != 31 then EndOfDecode(Decode_UNDEF); end;
    end;

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_pacda_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_pacda_xnsp_option__7">​</a>

Is the 64-bit name of the general-purpose source register or stack pointer, encoded in the “Rn” field.

###### Operation

<div>

    if source_is_sp then
        X{64}(d) = AddPACDA(X{64}(d), SP{64}());
    else
        X{64}(d) = AddPACDA(X{64}(d), X{64}(n));
    end;

</div>
