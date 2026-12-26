##### ​F6.1.1 AESD

##### F6.1.1 AESD

AES single round decryption.

It has encodings from the following instruction sets: A32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-1-AESD?lang=en#isa_aesd_iclass_a1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-1-AESD?lang=en#isa_aesd_iclass_a1">A1</a>) and T32 (<a href="/documentation/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-1-AESD?lang=en#isa_aesd_iclass_t1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-F-The-AArch32-Instruction-Sets/-Chapter-F6-T32-and-A32-Advanced-SIMD-and-Floating-point-Instruction-Descriptions/-F6-1-Alphabetical-list-of-Advanced-SIMD-and-floating-point-instructions/-F6-1-1-AESD?lang=en#isa_aesd_iclass_t1">T1</a>).

###### A1

###### (FEAT_AES)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a05d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a05d" />

</div>

###### Encoding

<div>

    AESD.<dt>  <Qd>, <Qm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_AES) then Undefined(); end;
    if size != ‘00’ then Undefined(); end;
    if Vd[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

###### T1

###### (FEAT_AES)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a463?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a463" />

</div>

###### Encoding

<div>

    AESD.<dt>  <Qd>, <Qm>

</div>

###### Decode for this encoding

<div>

    if InITBlock() then UnpredictableProcedure(); end;
    if !IsFeatureImplemented(FEAT_AES) then Undefined(); end;
    if size != ‘00’ then Undefined(); end;
    if Vd[0] == ‘1’ || Vm[0] == ‘1’ then Undefined(); end;
    let d : integer = UInt(D::Vd);
    let m : integer = UInt(M::Vm);

</div>

For more information about the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior of this instruction, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K1-Architectural-Constraints-on-UNPREDICTABLE-Behaviors?lang=en#cjaegdjc">Architectural Constraints on <span class="small">UNPREDICTABLE</span> behaviors</a>.

###### Assembler Symbols

\<dt\>  
<a href="" id="isa_aesd_dt_00_8__3">​</a>

Is the data type, encoded in “size”:

| **size** | **\<dt\>** |
|----------|------------|
| `00`     | `8`        |
| `01`     | `RESERVED` |
| `1x`     | `RESERVED` |

<!-- -->

\<Qd\>  
<a href="" id="isa_aesd_d_vd__4">​</a>

Is the 128-bit name of the SIMD&FP destination register, encoded in the “D:Vd” field as \<Qd\>\*2.

<!-- -->

\<Qm\>  
<a href="" id="isa_aesd_m_vm__8">​</a>

Is the 128-bit name of the SIMD&FP source register, encoded in the “M:Vm” field as \<Qm\>\*2.

###### Operation

<div>

    if ConditionPassed() then
        EncodingSpecificOperations(); CheckCryptoEnabled32();
        let operand1 : bits(128) = Q(d>>1);
        let operand2 : bits(128) = Q(m>>1);
        Q(d>>1) = AESInvSubBytes(AESInvShiftRows(operand1 XOR operand2));
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-5-About-the-DIT-bit?lang=en#beiidceg">About the DIT bit</a>.
