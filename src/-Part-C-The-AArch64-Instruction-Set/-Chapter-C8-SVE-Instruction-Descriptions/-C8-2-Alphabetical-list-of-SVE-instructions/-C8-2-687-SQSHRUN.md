##### ​C8.2.687
SQSHRUN

##### C8.2.687 SQSHRUN

Signed saturating shift right narrow by immediate to interleaved unsigned integer

This instruction shifts right by an immediate value the signed integer value in each element of the two source vectors, and places the two-way interleaved truncated results in the half-width destination elements. Each result element is saturated to the half-width N-bit element’s unsigned integer range 0 to (2<sup>N</sup>)-1. The immediate shift amount is an unsigned value in the range 1 to number of bits per destination element.

This instruction is unpredicated.

###### SVE2

###### (FEAT_SVE2p3 \|\| FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8993d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8993d" />

</div>

###### Encoding

<div>

    SQSHRUN  <Zd>.<T>, { <Zn1>.<Tb>-<Zn2>.<Tb> }, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
        EndOfDecode(Decode_UNDEF);
    end;
    if tsize == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << HighestSetBitNZ(tsize);
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd);
    let shift : integer = 2 * esize - UInt(tsize::imm3);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_sqshrun_z_mz2_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_sqshrun_z_mz2_t__107">​</a>

Is the size specifier, encoded in “tsize”:

| **tsize** | **\<T\>**  |
|-----------|------------|
| `00`      | `RESERVED` |
| `01`      | `B`        |
| `1x`      | `H`        |

<!-- -->

\<Zn1\>  
<a href="" id="isa_sqshrun_z_mz2_zn1__4">​</a>

Is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<!-- -->

\<Tb\>  
<a href="" id="isa_sqshrun_z_mz2_tb__22">​</a>

Is the size specifier, encoded in “tsize”:

| **tsize** | **\<Tb\>** |
|-----------|------------|
| `00`      | `RESERVED` |
| `01`      | `H`        |
| `1x`      | `S`        |

<!-- -->

\<Zn2\>  
<a href="" id="isa_sqshrun_z_mz2_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<const\>  
<a href="" id="isa_sqshrun_z_mz2_const__13">​</a>

Is the immediate shift amount, in the range 1 to number of bits per element, encoded in the “tsize:imm3” fields.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV (2 * esize);
    var result : bits(VL);
    for e = 0 to elements-1 do
        for i = 0 to 1 do
            let operand : bits(VL) = Z{VL}(n+i);
            let element : bits(2*esize) = GetElem{2*esize, VL}(operand, e);
            let res : integer = SInt(element) >> shift;
            result = SetElem{VL, esize}(result, 2*e + i, UnsignedSat{esize}(res));
        end;
    end;
    Z{VL}(d) = result;

</div>
