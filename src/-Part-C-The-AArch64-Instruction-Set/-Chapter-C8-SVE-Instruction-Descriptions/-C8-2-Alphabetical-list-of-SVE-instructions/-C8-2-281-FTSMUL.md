##### ​C8.2.281
FTSMUL

##### C8.2.281 FTSMUL

Floating-point trigonometric starting value

This instruction multiplies each element of the first source vector by itself, replaces the sign-bit of each product with the least-significant bit of the corresponding element of the second source vector, and places the results in the destination vector. This instruction is unpredicated.

`FTSMUL` can be combined with `FTMAD` and `FTSSEL` to calculate values for sin(x) and cos(x). The use of the second operand is consistent with it holding an integer corresponding to the desired sine-wave quadrant when used in conjunction with `FTMAD`.

Note: `FTSMUL`, `FTMAD`, and `FTSSEL` can be used to calculate values for sin(k) and correspondingly cos(k-π/2) using an intermediate value x, in the range -π/4 \< x ≤ π/4, and a quadrant q where k = qπ/2 + x, using a Taylor Series approximation. `FTSMUL` can be used to calculate x<sup>2</sup>, and to insert q\<0\> into the most-significant bit, indicating the desired odd versus even Taylor Series to be used in `FTMAD`. Repeated uses of `FTMAD` can be performed on this value with decreasing immediate index operands, to produce a single accumulated value approximating the Taylor Series result with a single outstanding factor. `FTSSEL` can be used to apply the final factor of x, 1.0, -x, or -1.0, dependent on the corresponding sine-wave quadrant q\<1:0\>, to produce a final sin() or cos() value.

This instruction is illegal when executed in Streaming SVE mode, unless FEAT_SME_FA64 is implemented and enabled.

###### SVE

###### (FEAT_SVE)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a017?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a017" />

</div>

###### Encoding

<div>

    FTSMUL  <Zd>.<T>, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) then EndOfDecode(Decode_UNDEF); end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_ftsmul_z_zz_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_ftsmul_z_zz_t_fmul_hsd">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_ftsmul_z_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_ftsmul_z_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckNonStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
        var res : bits(esize);
        let product : bits(esize) = FPTrigSMul{esize}(element1, element2, FPCR());
        res = product;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(d) = result;

</div>
