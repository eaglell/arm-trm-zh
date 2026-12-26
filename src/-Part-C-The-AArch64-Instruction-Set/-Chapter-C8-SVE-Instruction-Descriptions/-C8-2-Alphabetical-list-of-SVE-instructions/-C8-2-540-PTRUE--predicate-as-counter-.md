##### ​C8.2.540
PTRUE (predicate as counter)

##### C8.2.540 PTRUE (predicate as counter)

Initialize predicate-as-counter to all active

This instruction sets the destination predicate as all Active elements, using the predicate-as-counter encoding.

###### SVE2

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a022?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a022" />

</div>

###### Encoding

<div>

    PTRUE  <PNd>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = UInt(‘1’::PNd);

</div>

###### Assembler Symbols

\<PNd\>  
<a href="" id="isa_ptrue_pn_i_pnd">​</a>

Is the name of the destination scalable predicate register PN8-PN15, with predicate-as-counter encoding, encoded as “PNd” plus 8.

<!-- -->

\<T\>  
<a href="" id="isa_ptrue_pn_i_t__72">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SVE2p1) then CheckSVEEnabled(); else CheckStreamingSVEEnabled(); end;
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let result : bits(PL) = EncodePredCount{PL}(esize, elements, elements, FALSE);
    P{PL}(d) = result;

</div>
