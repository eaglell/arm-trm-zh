##### ​C8.2.133 DUP
(indexed)

##### C8.2.133 DUP (indexed)

Broadcast indexed element to vector (unpredicated)

This instruction unconditionally broadcasts the indexed source vector element into each element of the destination vector. This instruction is unpredicated.

The immediate element index is in the range of 0 to 63 (bytes), 31 (halfwords), 15 (words), 7 (doublewords) or 3 (quadwords). Selecting an element beyond the accessible vector length causes the destination vector to be set to zero.

This instruction is used by the alias <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-474-MOV--SIMD-FP-scalar--unpredicated-?lang=en#isa_mov_dup_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-474-MOV--SIMD-FP-scalar--unpredicated-?lang=en#isa_mov_dup_z_zi">MOV (SIMD&amp;FP scalar, unpredicated)</a>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e8a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e8a" />

</div>

###### Encoding

<div>

    DUP  <Zd>.<T>, <Zn>.<T>[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if tsz == ‘00000’ then EndOfDecode(Decode_UNDEF); end;
    let lsb : integer{} = LowestSetBit(tsz);
    let esize : integer{} = 8 << lsb;
    let imm : bits(7) = imm2::tsz;
    let index : integer{} = UInt(imm[6:(lsb+1)]);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_dup_z_zi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_dup_z_zi_t__33">​</a>

Is the size specifier, encoded in “tsz”:

| **tsz** | **\<T\>**  |
|---------|------------|
| `00000` | `RESERVED` |
| `xxxx1` | `B`        |
| `xxx10` | `H`        |
| `xx100` | `S`        |
| `x1000` | `D`        |
| `10000` | `Q`        |

<!-- -->

\<Zn\>  
<a href="" id="isa_dup_z_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_dup_z_zi_imm__47">​</a>

Is the immediate index, in the range 0 to one less than the number of elements in 512 bits, encoded in “imm2:tsz”.

###### Alias Conditions

| **Alias**                            | **Is preferred when**     |
|--------------------------------------|---------------------------|
| `MOV (SIMD&FP scalar, unpredicated)` | `BitCount(imm2:tsz) == 1` |
| `MOV (SIMD&FP scalar, unpredicated)` | `BitCount(imm2:tsz) > 1`  |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let operand1 : bits(VL) = if index < elements then Z{VL}(n) else Zeros{VL};
    var result : bits(VL);
    var element : bits(esize);
    if index >= elements then
        element = Zeros{esize};
    else
        element = GetElem{esize, VL}(operand1, index);
    end;
    result = Replicate{VL}(element);
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
