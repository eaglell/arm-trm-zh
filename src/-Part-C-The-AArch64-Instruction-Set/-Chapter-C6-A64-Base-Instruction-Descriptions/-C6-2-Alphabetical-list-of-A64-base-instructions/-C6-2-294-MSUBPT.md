##### ​C6.2.294 MSUBPT

##### C6.2.294 MSUBPT

Multiply-subtract checked pointer

This instruction multiplies two register values, subtracts the product from a third register value, and writes the result to the destination register. The intermediate product is treated as the offset.

If the operation would have generated a result where the most significant 8 bits of the result register differ from the most significant 8 bits of the base register, then the result is modified such that it is likely to be non-canonical when used as an address.

If the intermediate product cannot be correctly represented as a 64-bit two’s complement value, then the result is modified such that it is likely to be non-canonical when used as an address.

###### Integer

###### (FEAT_CPA)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898cd?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898cd" />

</div>

###### Encoding

<div>

    MSUBPT  <Xd>, <Xn>, <Xm>, <Xa>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_CPA) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(Rm);
    let a : integer{} = UInt(Ra);

</div>

###### Assembler Symbols

\<Xd\>  
<a href="" id="isa_msubpt_xdorxzr__6">​</a>

Is the 64-bit name of the general-purpose destination register, encoded in the “Rd” field.

<!-- -->

\<Xn\>  
<a href="" id="isa_msubpt_xnorxzr__13">​</a>

Is the 64-bit name of the first general-purpose source register holding the multiplicand, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_msubpt_xmorxzr__9">​</a>

Is the 64-bit name of the second general-purpose source register holding the multiplier, encoded in the “Rm” field.

<!-- -->

\<Xa\>  
<a href="" id="isa_msubpt_xaorxzr__2">​</a>

Is the 64-bit name of the third general-purpose source register holding the minuend, encoded in the “Ra” field.

###### Operation

<div>

    let operand1 : bits(64) = X{64}(n);
    let operand2 : bits(64) = X{64}(m);
    let operand3 : bits(64) = X{64}(a);
    var result : bits(64);
    let product : integer = SInt(operand1) * SInt(operand2);
    // Signed and unsigned twos complement arithmetic are equivalent if only a
    // fixed number of bits are considered.
    result = operand3 - product[63:0];
    let overflow : boolean = (product != SInt(product[63:0]));
    result = PointerMultiplyAddCheck(result, operand3, overflow);
    X{64}(d) = result;

</div>
