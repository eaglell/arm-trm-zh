##### ​F6.1.223 VSELEQ, VSELGE, VSELGT,
VSELVS

##### F6.1.223 VSELEQ, VSELGE, VSELGT, VSELVS

Floating-point conditional select allows the destination register to take the value in either one or the other source register according to the condition codes in the <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjagbhbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjagbhbh">APSR</a>.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-223-VSELEQ--VSELGE--VSELGT--VSELVS?lang=en#isa_vsel_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-223-VSELEQ--VSELGE--VSELGT--VSELVS?lang=en#isa_vsel_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-223-VSELEQ--VSELGE--VSELGT--VSELVS?lang=en#isa_vsel_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-223-VSELEQ--VSELGE--VSELGT--VSELVS?lang=en#isa_vsel_iclass_t1">T1</a>).

###### A1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b281?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b281" />

</div>

###### Encoding for the Equal, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '00' && size == '01')`

<div>

    VSELEQ.F16  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Equal, single-precision scalar variant

Applies when `(cc == '00' && size == '10')`

<div>

    VSELEQ.F32  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Equal, double-precision scalar variant

Applies when `(cc == '00' && size == '11')`

<div>

    VSELEQ.F64  <Dd>, <Dn>, <Dm> // (Cannot be conditional)

</div>

###### Encoding for the Greater than or Equal, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '10' && size == '01')`

<div>

    VSELGE.F16  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Greater than or Equal, single-precision scalar variant

Applies when `(cc == '10' && size == '10')`

<div>

    VSELGE.F32  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Greater than or Equal, double-precision scalar variant

Applies when `(cc == '10' && size == '11')`

<div>

    VSELGE.F64  <Dd>, <Dn>, <Dm> // (Cannot be conditional)

</div>

###### Encoding for the Greater than, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '11' && size == '01')`

<div>

    VSELGT.F16  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Greater than, single-precision scalar variant

Applies when `(cc == '11' && size == '10')`

<div>

    VSELGT.F32  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Greater than, double-precision scalar variant

Applies when `(cc == '11' && size == '11')`

<div>

    VSELGT.F64  <Dd>, <Dn>, <Dm> // (Cannot be conditional)

</div>

###### Encoding for the Unordered, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '01' && size == '01')`

<div>

    VSELVS.F16  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Unordered, single-precision scalar variant

Applies when `(cc == '01' && size == '10')`

<div>

    VSELVS.F32  <Sd>, <Sn>, <Sm> // (Cannot be conditional)

</div>

###### Encoding for the Unordered, double-precision scalar variant

Applies when `(cc == '01' && size == '11')`

<div>

    VSELVS.F64  <Dd>, <Dn>, <Dm> // (Cannot be conditional)

</div>

###### Decode for all variants of this encoding

<div>

    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);
    let condition : bits(4) = cc::(cc[1] XOR cc[0])::‘0’;

</div>

###### T1

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae8b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae8b" />

</div>

###### Encoding for the Equal, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '00' && size == '01')`

<div>

    VSELEQ.F16  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Equal, single-precision scalar variant

Applies when `(cc == '00' && size == '10')`

<div>

    VSELEQ.F32  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Equal, double-precision scalar variant

Applies when `(cc == '00' && size == '11')`

<div>

    VSELEQ.F64  <Dd>, <Dn>, <Dm> // (Not permitted in IT block)

</div>

###### Encoding for the Greater than or Equal, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '10' && size == '01')`

<div>

    VSELGE.F16  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Greater than or Equal, single-precision scalar variant

Applies when `(cc == '10' && size == '10')`

<div>

    VSELGE.F32  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Greater than or Equal, double-precision scalar variant

Applies when `(cc == '10' && size == '11')`

<div>

    VSELGE.F64  <Dd>, <Dn>, <Dm> // (Not permitted in IT block)

</div>

###### Encoding for the Greater than, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '11' && size == '01')`

<div>

    VSELGT.F16  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Greater than, single-precision scalar variant

Applies when `(cc == '11' && size == '10')`

<div>

    VSELGT.F32  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Greater than, double-precision scalar variant

Applies when `(cc == '11' && size == '11')`

<div>

    VSELGT.F64  <Dd>, <Dn>, <Dm> // (Not permitted in IT block)

</div>

###### Encoding for the Unordered, half-precision scalar variant

(FEAT_FP16) Applies when `(cc == '01' && size == '01')`

<div>

    VSELVS.F16  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Unordered, single-precision scalar variant

Applies when `(cc == '01' && size == '10')`

<div>

    VSELVS.F32  <Sd>, <Sn>, <Sm> // (Not permitted in IT block)

</div>

###### Encoding for the Unordered, double-precision scalar variant

Applies when `(cc == '01' && size == '11')`

<div>

    VSELVS.F64  <Dd>, <Dn>, <Dm> // (Not permitted in IT block)

</div>

###### Decode for all variants of this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if size == ‘00’ || (size == ‘01’ && !IsFeatureImplemented(FEAT_FP16)) then Undefined(); end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = if size == ‘11’ then UInt(D::Vd) else UInt(Vd::D);
    let n : integer = if size == ‘11’ then UInt(N::Vn) else UInt(Vn::N);
    let m : integer = if size == ‘11’ then UInt(M::Vm) else UInt(Vm::M);
    let condition : bits(4) = cc::(cc[1] XOR cc[0])::‘0’;

</div>

###### <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior

If `InITBlock()`, then one of the following behaviors must occur:

- The instruction is <span class="small">UNDEFINED</span>.

- The instruction executes as if it passes the Condition code check.

- The instruction executes as NOP. This means it behaves as if it fails the Condition code check.

###### Assembler Symbols

\<Sd\>  
<a href="" id="isa_vsel_vd_d">​</a>

Is the 32-bit name of the SIMD&FP destination register, encoded in the “Vd:D” field.

<!-- -->

\<Sn\>  
<a href="" id="isa_vsel_vn_n">​</a>

Is the 32-bit name of the first SIMD&FP source register, encoded in the “Vn:N” field.

<!-- -->

\<Sm\>  
<a href="" id="isa_vsel_vm_m">​</a>

Is the 32-bit name of the second SIMD&FP source register, encoded in the “Vm:M” field.

<!-- -->

\<Dd\>  
<a href="" id="isa_vsel_d_vd">​</a>

Is the 64-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field.

<!-- -->

\<Dn\>  
<a href="" id="isa_vsel_n_vn">​</a>

Is the 64-bit name of the first SIMD&FP source register, encoded in the “N:Vn” field.

<!-- -->

\<Dm\>  
<a href="" id="isa_vsel_m_vm">​</a>

Is the 64-bit name of the second SIMD&FP source register, encoded in the “M:Vm” field.

###### Operation

<div>

    EncodingSpecificOperations();
    CheckVFPEnabled(TRUE);
    case esize of
        when 16 =>
            H(d) = if ConditionHolds(condition) then H(n) else H(m);
        when 32 =>
            S(d) = if ConditionHolds(condition) then S(n) else S(m);
        when 64 =>
            D(d) = if ConditionHolds(condition) then D(n) else D(m);
    end;

</div>
