##### ​C6.2.467 SUBPT

##### C6.2.467 SUBPT

Subtract checked pointer

This instruction subtracts an optionally-shifted register value from a base address register value, and writes the result to the destination register. The optionally-shifted register value is treated as the offset.

If the operation would have generated a result where the most significant 8 bits of the result register differ from the most significant 8 bits of the base register, then the result is modified such that it is likely to be non-canonical when used as an address.

###### Integer

###### (FEAT_CPA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa11?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa11" />

</div>

###### Encoding

<div>

    SUBPT  <Xd|SP>, <Xn|SP>, <Xm>{, LSL #<amount>}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_CPA) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let shift : integer = UInt(imm3);

</div>

###### Assembler Symbols

\<Xd\|SP\>  
<a href="" id="isa_subpt_xdsp_option__3">​</a>

Is the 64-bit name of the general-purpose destination register or stack pointer, encoded in the “Rd” field.

<!-- -->

\<Xn\|SP\>  
<a href="" id="isa_subpt_xnsp_option__5">​</a>

Is the 64-bit name of the first general-purpose source register or stack pointer, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_subpt_xmorxzr__4">​</a>

Is the 64-bit name of the second general-purpose source register, encoded in the “Rm” field.

<!-- -->

\<amount\>  
<a href="" id="isa_subpt_amount__3">​</a>

Is the left shift amount, in the range 0 to 7, defaulting to 0, encoded in the “imm3” field.

###### Operation

<div>

    var result : bits(64);
    let base : bits(64) = if n == 31 then SP{64}() else X{64}(n);
    let offset : bits(64) = LSL(X{64}(m), shift);
    result = base - offset;
    result = PointerAddCheck(result, base);
    if d == 31 then
        SP{64}() = result;
    else
        X{64}(d) = result;
    end;

</div>
