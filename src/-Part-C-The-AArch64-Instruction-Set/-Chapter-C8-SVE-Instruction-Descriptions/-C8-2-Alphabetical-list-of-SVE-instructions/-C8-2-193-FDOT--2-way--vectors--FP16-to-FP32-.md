##### ​C8.2.193 FDOT
(2-way, vectors, FP16 to FP32)

##### C8.2.193 FDOT (2-way, vectors, FP16 to FP32)

Half-precision dot product to single-precision

This instruction calculates the fused sum-of-products of a pair of half-precision values in the 32-bit elements of the first and second source vectors. The sum-of-products is rounded before being added to the corresponding single-precision element of the destination vector.

This instruction is unpredicated.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a20a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a20a" />

</div>

###### Encoding

<div>

    FDOT  <Zda>.S, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fdot_z_zzz_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fdot_z_zzz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fdot_z_zzz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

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
        let elt1_a : bits(hsize) = GetElem{hsize, VL}(operand1, 2 * e + 0);
        let elt1_b : bits(hsize) = GetElem{hsize, VL}(operand1, 2 * e + 1);
        let elt2_a : bits(hsize) = GetElem{hsize, VL}(operand2, 2 * e + 0);
        let elt2_b : bits(hsize) = GetElem{hsize, VL}(operand2, 2 * e + 1);
        var sum : bits(esize) = GetElem{esize, VL}(operand3, e);
        sum = FPDotAdd(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
