##### ​C8.2.52
BFDOT (indexed)

##### C8.2.52 BFDOT (indexed)

BFloat16 dot product by indexed element to single-precision

This instruction does the following:

- If FEAT_EBF16 is not implemented or FPCR.EBF is 0, it performs an unfused sum-of-products of each pair of adjacent BFloat16 elements in the 32-bit elements of the first source vector with the pair of BFloat16 elements in the indexed 32-bit element from the corresponding 128-bit segment of the second source vector. The single-precision products are rounded before they are summed to generate the sum-of-products, and the sum-of-products is rounded before accumulation into the corresponding single-precision destination element.

- If FEAT_EBF16 is implemented and FPCR.EBF is 1, it performs a fused sum-of-products of each pair of adjacent BFloat16 elements in the 32-bit elements of the first source vector with the pair of BFloat16 elements in the indexed 32-bit element from the corresponding 128-bit segment of the second source vector. The sum-of-products is rounded before accumulation into the corresponding single-precision destination element.

The BFloat16 pairs within the second source vector are specified using an immediate index that selects the same BFloat16 pair position within each 128-bit vector segment.

This instruction is unpredicated.

###### SVE

###### ((FEAT_SVE \|\| FEAT_SME) && FEAT_BF16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a474?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a474" />

</div>

###### Encoding

<div>

    BFDOT  <Zda>.S, <Zn>.H, <Zm>.H[<imm>]

</div>

###### Decode for this encoding

<div>

    if ((!IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME)) ||
        !IsFeatureImplemented(FEAT_BF16)) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let esize : integer{} = 32;
    let hsize : integer{} = esize DIV 2;
    let index : integer = UInt(i2);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_bfdot_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfdot_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfdot_z_zzzi_zm__4">​</a>

Is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_bfdot_z_zzzi_imm__35">​</a>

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
        sum = BFDotAdd(sum, elt1_a, elt1_b, elt2_a, elt2_b, FPCR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
