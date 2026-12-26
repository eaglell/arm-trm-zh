##### ​C7.2.18
BFMLALB, BFMLALT (by element)

##### C7.2.18 BFMLALB, BFMLALT (by element)

BFloat16 multiply-add to single-precision (by element)

This instruction widens the even-numbered or odd-numbered BFloat16 elements of the first source vector, and the indexed BFloat16 element of the second source vector, to single-precision format and multiplies them. The products are added without intermediate rounding to the corresponding single-precision elements of the destination vector.

###### Vector

###### (FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b48?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b48" />

</div>

###### Encoding

<div>

    BFMLAL<bt>  <Vd>.4S, <Vn>.8H, <Vm>.H[<index>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_BF16) then EndOfDecode(Decode_UNDEF); end;
    let d : integer{} = UInt(Rd);
    let n : integer{} = UInt(Rn);
    let m : integer{} = UInt(‘0’::Rm);
    let index : integer{} = UInt(H::L::M);
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;
    let elements : integer{} = 128 DIV esize;
    let sel : integer{} = UInt(Q);

</div>

###### Assembler Symbols

\<bt\>  
<a href="" id="isa_bfmlal_advsimd_elt_bt_option">​</a>

Is the bottom or top element specifier, encoded in “Q”:

| **Q** | **\<bt\>** |
|-------|------------|
| `0`   | `B`        |
| `1`   | `T`        |

<!-- -->

\<Vd\>  
<a href="" id="isa_bfmlal_advsimd_elt_vd">​</a>

Is the name of the SIMD&FP destination register, encoded in the “Rd” field.

<!-- -->

\<Vn\>  
<a href="" id="isa_bfmlal_advsimd_elt_vn__2">​</a>

Is the name of the first SIMD&FP source register, encoded in the “Rn” field.

<!-- -->

\<Vm\>  
<a href="" id="isa_bfmlal_advsimd_elt_vm__2">​</a>

Is the name of the second SIMD&FP source register, in the range V0 to V15, encoded in the “Rm” field.

<!-- -->

\<index\>  
<a href="" id="isa_bfmlal_advsimd_elt_index__8">​</a>

Is the element index, in the range 0 to 7, encoded in the “H:L:M” fields.

###### Operation

<div>

    AArch64_CheckFPAdvSIMDEnabled();
    var result : bits(128);
    let operand1 : bits(128) = V{128}(n);
    let operand2 : bits(128) = V{128}(m);
    let operand3 : bits(128) = V{128}(d);
    let element2 : bits(hsize) = GetElem{hsize, 128}(operand2, index);
    for e = 0 to elements-1 do
        let element1 : bits(hsize) = GetElem{hsize, 128}(operand1, 2 * e + sel);
        let addend : bits(esize) = GetElem{esize, 128}(operand3, e);
        let sum : bits(esize) = BFMulAddH(addend, element1, element2, FPCR());
        result = SetElem{128, esize}(result, e, sum);
    end;
    V{128}(d) = result;

</div>
