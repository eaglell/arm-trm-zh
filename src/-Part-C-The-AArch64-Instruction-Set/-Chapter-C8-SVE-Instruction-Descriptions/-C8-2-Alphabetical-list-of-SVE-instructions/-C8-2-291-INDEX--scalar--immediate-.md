##### ​C8.2.291
INDEX (scalar, immediate)

##### C8.2.291 INDEX (scalar, immediate)

Create index starting from general-purpose register and incremented by immediate

This instruction populates the destination vector by setting the first element to the first signed scalar integer operand and monotonically incrementing the value by the second signed immediate integer operand for each subsequent element. The scalar source operand is a general-purpose register in which only the least significant bits corresponding to the vector element size are used and any remaining bits are ignored. This instruction is unpredicated.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f5f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f5f" />

</div>

###### Encoding

<div>

    INDEX  <Zd>.<T>, <R><n>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Rn);
    let d : integer = UInt(Zd);
    let imm : integer = SInt(imm5);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_index_z_ri_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_index_z_ri_t__57">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<R\>  
<a href="" id="isa_index_z_ri_r__6">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<R\>** |
|----------|-----------|
| `00`     | `W`       |
| `01`     | `W`       |
| `10`     | `W`       |
| `11`     | `X`       |

<!-- -->

\<n\>  
<a href="" id="isa_index_z_ri_n__5">​</a>

Is the number \[0-30\] of the source general-purpose register or the name ZR (31), encoded in the “Rn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_index_z_ri_imm__43">​</a>

Is the signed immediate operand, in the range -16 to 15, encoded in the “imm5” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(esize) = X{esize}(n);
    let element1 : integer = SInt(operand1);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let index : integer = element1 + e * imm;
        result = SetElem{VL, esize}(result, e, index[esize-1:0]);
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
