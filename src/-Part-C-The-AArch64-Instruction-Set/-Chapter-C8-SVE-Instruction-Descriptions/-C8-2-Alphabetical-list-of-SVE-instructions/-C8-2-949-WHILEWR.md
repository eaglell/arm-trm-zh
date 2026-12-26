##### ​C8.2.949
WHILEWR

##### C8.2.949 WHILEWR

While free of write-after-read/write conflicts

This instruction checks two addresses for a conflict or overlap between address ranges of the form \[addr,addr+VL÷8), where VL is the accessible vector length in bits, that could result in a loop-carried dependency through memory due to the use of these addresses by contiguous load and store instructions within the same iteration of a loop. Generate a predicate whose elements are true while the addresses cannot conflict within the same iteration, and false thereafter. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

###### SVE2

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89919?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89919" />

</div>

###### Encoding

<div>

    WHILEWR  <Pd>.<T>, <Xn>, <Xm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let d : integer = UInt(Pd);

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_whilewr_p_rr_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_whilewr_p_rr_t__71">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Xn\>  
<a href="" id="isa_whilewr_p_rr_xn__4">​</a>

Is the 64-bit name of the first source general-purpose register, encoded in the “Rn” field.

<!-- -->

\<Xm\>  
<a href="" id="isa_whilewr_p_rr_xm__6">​</a>

Is the 64-bit name of the second source general-purpose register, encoded in the “Rm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = Ones{PL};
    let src1 : bits(64) = X{64}(n);
    let src2 : bits(64) = X{64}(m);
    let operand1 : integer = UInt(src1);
    let operand2 : integer = UInt(src2);
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    let diff : integer = (operand2 - operand1) DIVRM (esize DIV 8);
    for e = 0 to elements-1 do
        var pelement : bits(psize);
        if diff <= 0 || e < diff then
            pelement = ZeroExtend{psize}(‘1’);
        else
            pelement = ZeroExtend{psize}(‘0’);
        end;
        result = SetElem{PL, psize}(result, e, pelement);
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
    P{PL}(d) = result;

</div>
