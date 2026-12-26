##### ​C8.2.99
CLASTA (scalar)

##### C8.2.99 CLASTA (scalar)

Conditionally extract element after last to general-purpose register

This instruction extracts and zero-extends the element after the Last active element, or if the Last active element is the final element it extracts element zero, from the source vector register, and destructively places the zero-extended value in the destination and first source general-purpose register. If there are no Active elements, the least significant element-size bits of the destination and first source general-purpose register are destructively zero-extended.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b23b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b23b" />

</div>

###### Encoding

<div>

    CLASTA  <R><dn>, <Pg>, <R><dn>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let dn : integer = UInt(Rdn);
    let m : integer = UInt(Zm);
    let csize : integer{} = if esize < 64 then 32 else 64;

</div>

###### Assembler Symbols

\<R\>  
<a href="" id="isa_clasta_r_p_z_r__2">​</a>

Is a width specifier, encoded in “size”:

| **size** | **\<R\>** |
|----------|-----------|
| `00`     | `W`       |
| `01`     | `W`       |
| `10`     | `W`       |
| `11`     | `X`       |

<!-- -->

\<dn\>  
<a href="" id="isa_clasta_r_p_z_dn">​</a>

Is the number \[0-30\] of the source and destination general-purpose register or the name ZR (31), encoded in the “Rdn” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_clasta_r_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_clasta_r_p_z_zm__5">​</a>

Is the name of the source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<T\>  
<a href="" id="isa_clasta_r_p_z_t__19">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(esize) = X{esize}(dn);
    let operand2 : bits(VL) = Z{VL}(m);
    var result : bits(csize);
    var last : integer = LastActiveElement{PL}(mask, esize);
    if last < 0 then
        result = ZeroExtend{csize}(operand1);
    else
        last = last + 1;
        if last >= elements then last = 0; end;
        result = ZeroExtend{csize}(GetElem{esize, VL}(operand2, last));
    end;
    X{csize}(dn) = result;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
