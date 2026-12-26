##### ​C8.2.509 PEXT
(predicate)

##### C8.2.509 PEXT (predicate)

Predicate extract from predicate-as-counter

This instruction converts the source predicate-as-counter into a four register wide predicate-as-mask, and copies the portion of the mask value selected by the portion index to the destination predicate register. A portion corresponds to a one predicate register fraction of the wider predicate-as-mask value.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab9b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab9b" />

</div>

###### Encoding

<div>

    PEXT  <Pd>.<T>, <PNn>[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(‘1’::PNn);
    let d : integer = UInt(Pd);
    let part : integer = UInt(imm2);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_pext_pn_rr_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_pext_pn_rr_t__67">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<PNn\>  
<a href="" id="isa_pext_pn_rr_pnn__2">​</a>

Is the name of the first source scalable predicate register PN8-PN15, with predicate-as-counter encoding, encoded as “PNn” plus 8.

<!-- -->

\<imm\>  
<a href="" id="isa_pext_pn_rr_imm__81">​</a>

Is the portion index, in the range 0 to 3, encoded in the “imm2” field.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SVE2p1) then CheckSVEEnabled(); else CheckStreamingSVEEnabled(); end;
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let pred : bits(PL) = P{PL}(n);
    let mask : bits(PL*4) = CounterToPredicate{PL*4}(pred[15:0]);
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let pbit : bit = PredicateElement{PL*4}(mask, part * elements + e, esize);
        result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
    end;
    P{PL}(d) = result;

</div>
