##### ​C8.2.97 CDOT
(vectors)

##### C8.2.97 CDOT (vectors)

Complex integer dot product

This instruction delimits the source vectors into pairs of 8-bit or 16-bit signed integer complex numbers. Within each pair, the complex numbers in the first source vector are multiplied by the corresponding complex numbers in the second source vector and the resulting wide real or wide imaginary part of the product is accumulated into a 32-bit or 64-bit destination vector element that overlaps all four of the elements that comprise a pair of complex number values in the first source vector.

As a result each instruction implicitly deinterleaves the real and imaginary components of their complex number inputs, so that the destination vector accumulates 4×wide real sums or 4×wide imaginary sums.

The complex numbers in the second source vector are rotated by 0, 90, 180, or 270 degrees in the direction from the positive real axis towards the positive imaginary axis, when considered in polar representation, by performing the following transformations prior to the dot product operations:

- If the rotation is \#0, the imaginary parts of the complex numbers in the second source vector are negated. The destination vector therefore accumulates the real parts of a complex dot product.
- If the rotation is \#90, the real and imaginary parts of the complex numbers the second source vector are swapped. The destination vector therefore accumulates the imaginary parts of a complex dot product.
- If the rotation is \#180, there is no transformation. The destination vector therefore accumulates the real parts of a complex conjugate dot product.
- If the rotation is \#270, the real parts of the complex numbers in the second source vector are negated and then swapped with the imaginary parts. The destination vector therefore accumulates the imaginary parts of a complex conjugate dot product.

Each complex number is represented in a vector register as an even/odd pair of elements with the real part in the even-numbered element and the imaginary part in the odd-numbered element.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a83a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a83a" />

</div>

###### Encoding

<div>

    CDOT  <Zda>.<T>, <Zn>.<Tb>, <Zm>.<Tb>, <const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size IN {‘0x’} then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let sel_a : integer{} = UInt(rot[0]);
    let sel_b : integer{} = UInt(NOT rot[0]);
    let sub_i : boolean = (rot[0] == rot[1]);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_cdot_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<T\>  
<a href="" id="isa_cdot_z_zzz_t__18">​</a>

Is the size specifier, encoded in “size\<0\>”:

| **size\<0\>** | **\<T\>** |
|---------------|-----------|
| `0`           | `S`       |
| `1`           | `D`       |

<!-- -->

\<Zn\>  
<a href="" id="isa_cdot_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Tb\>  
<a href="" id="isa_cdot_z_zzz_tb__4">​</a>

Is the size specifier, encoded in “size\<0\>”:

| **size\<0\>** | **\<Tb\>** |
|---------------|------------|
| `0`           | `B`        |
| `1`           | `H`        |

<!-- -->

\<Zm\>  
<a href="" id="isa_cdot_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<const\>  
<a href="" id="isa_cdot_z_zzz_const__4">​</a>

Is the const specifier, encoded in “rot”:

| **rot** | **\<const\>** |
|---------|---------------|
| `00`    | `#0`          |
| `01`    | `#90`         |
| `10`    | `#180`        |
| `11`    | `#270`        |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        var res : bits(esize) = GetElem{esize, VL}(operand3, e);
        for i = 0 to 1 do
            let elt1_r : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand1, 4 * e + 2 * i + 0);
            let elt1_i : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand1, 4 * e + 2 * i + 1);
            let elt2_a : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand2, 4 * e + 2 * i + sel_a);
            let elt2_b : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand2, 4 * e + 2 * i + sel_b);
            if sub_i then
                res = (res + SInt(elt1_r) * SInt(elt2_a)) - SInt(elt1_i) * SInt(elt2_b);
            else
                res = res + SInt(elt1_r) * SInt(elt2_a) + SInt(elt1_i) * SInt(elt2_b);
            end;
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
