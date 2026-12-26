##### ​C8.2.194
FDOT (2-way, indexed, FP16 to FP32)

##### C8.2.194 FDOT (2-way, indexed, FP16 to FP32)

Half-precision dot product by indexed element to single-precision

This instruction calculates the fused sum-of-products of a pair of half-precision values in the 32-bit elements of the first source vector and a pair of half-precision values in the indexed 32-bit element from the corresponding 128-bit segment of the second source vector. The sum-of-products is rounded before being added to the corresponding single-precision element of the destination vector.

The half-precision pairs within the second source vector are specified using an immediate index that selects the same pair position within each 128-bit vector segment.

This instruction is unpredicated.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b09f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b09f" />

</div>

###### Encoding

<div>

    FDOT  <Zda>.S, <Zn>.H, <Zm>.H[<imm>]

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
    let index : integer = UInt(i2);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fdot_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fdot_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fdot_z_zzzi_zm__4">​</a>

Is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_fdot_z_zzzi_imm__35">​</a>

Is the immediate index of a pair of 16-bit elements within each 128-bit vector segment, in the range 0 to 3, encoded in the “i2” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        let elt1_a : bits(hsize) = GetElem{hsize, VL}(operand1, 2 * e + 0);
        let elt1_b : bits(hsize) = GetElem{hsize, VL}(operand1, 2 * e + 1);
        let elt2_a : bits(hsize) = operand2[(hsize * (2 * s + 0)) +: hsize];
        let elt2_b : bits(hsize) = operand2[(hsize * (2 * s + 1)) +: hsize];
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
