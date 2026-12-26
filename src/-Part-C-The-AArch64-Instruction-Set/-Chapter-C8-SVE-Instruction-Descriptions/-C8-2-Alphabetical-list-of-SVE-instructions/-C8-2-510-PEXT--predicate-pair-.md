##### ​C8.2.510 PEXT
(predicate pair)

##### C8.2.510 PEXT (predicate pair)

Predicate extract pair from predicate-as-counter

This instruction converts the source predicate-as-counter into a four register wide predicate-as-mask, and copies the two portions of the mask value selected by the portion index to the two destination predicate registers. A portion corresponds to a one predicate register fraction of the wider predicate-as-mask value.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a033?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a033" />

</div>

###### Encoding

<div>

    PEXT  { <Pd1>.<T>, <Pd2>.<T> }, <PNn>[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(‘1’::PNn);
    let d0 : integer = UInt(Pd);
    let d1 : integer = (UInt(Pd) + 1) MOD 16;
    let part : integer = UInt(i1);

</div>

###### Assembler Symbols

\<Pd1\>  
<a href="" id="isa_pext_pp_rr_pd1">​</a>

Is the name of the first destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_pext_pp_rr_t__67">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pd2\>  
<a href="" id="isa_pext_pp_rr_pd2">​</a>

Is the name of the second destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<PNn\>  
<a href="" id="isa_pext_pp_rr_pnn__2">​</a>

Is the name of the first source scalable predicate register PN8-PN15, with predicate-as-counter encoding, encoded as “PNn” plus 8.

<!-- -->

\<imm\>  
<a href="" id="isa_pext_pp_rr_imm__82">​</a>

Is the portion index, in the range 0 to 1, encoded in the “i1” field.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SVE2p1) then CheckSVEEnabled(); else CheckStreamingSVEEnabled(); end;
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let pred : bits(PL) = P{PL}(n);
    let mask : bits(PL*4) = CounterToPredicate{PL*4}(pred[15:0]);
    var result0 : bits(PL);
    var result1 : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let pbit : bit = PredicateElement{PL*4}(mask, part * 2 * elements + e, esize);
        result0 = SetElem{PL, psize}(result0, e, ZeroExtend{psize}(pbit));
    end;
    for e = 0 to elements-1 do
        let pbit : bit = PredicateElement{PL*4}(mask, part * 2 * elements + elements + e, esize);
        result1 = SetElem{PL, psize}(result1, e, ZeroExtend{psize}(pbit));
    end;
    P{PL}(d0) = result0;
    P{PL}(d1) = result1;

</div>
