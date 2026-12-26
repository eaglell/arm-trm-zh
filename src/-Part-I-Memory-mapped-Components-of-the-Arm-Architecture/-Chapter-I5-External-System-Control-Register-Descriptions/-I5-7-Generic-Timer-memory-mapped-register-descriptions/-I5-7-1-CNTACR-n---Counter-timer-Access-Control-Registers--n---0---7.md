##### ​I5.7.1
CNTACR<n>, Counter-timer Access Control Registers, n = 0 -
7

##### I5.7.1 CNTACR\<n\>, Counter-timer Access Control Registers, n = 0 - 7

The CNTACR\<n\> characteristics are:

Purpose  
Provides top-level access controls for the elements of a timer frame. CNTACR\<n\> provides the controls for frame CNTBaseN.

In addition to the CNTACR\<n\> control:

- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a> controls whether CNTACR\<n\> is accessible by Non-secure accesses.
- If frame CNTEL0BaseN is implemented, the <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-4-CNTEL0ACR--Counter-timer-EL0-Access-Control-Register?lang=en#reg_ext_cntel0acr">CNTEL0ACR</a> in frame CNTBaseN provides additional control of accesses to frame CNTEL0BaseN.

<!-- -->

Configuration  
It is <span class="small">IMPLEMENTATION DEFINED</span> whether CNTACR\<n\> is implemented in the Core power domain or in the Debug power domain.

For more information, see <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I2-System-Level-Implementation-of-the-Generic-Timer/-I2-1-About-the-Generic-Timer-specification/-I2-1-1-Registers-in-the-system-level-implementation-of-the-Generic-Timer?lang=en#ceghaiaf">‘Power and reset domains for the system level implementation of the Generic Timer’</a>.

Implemented only if the value of <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-16-CNTTIDR--Counter-timer-Timer-ID-Register?lang=en#reg_ext_cnttidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-16-CNTTIDR--Counter-timer-Timer-ID-Register?lang=en#reg_ext_cnttidr">CNTTIDR</a>.Frame\<n\> is 1.

An implementation of the counters might not provide configurable access to some or all of the features. In this case, the associated field in the CNTACR\<n\> register is:

- RAZ/WI if access is always denied.
- RAO/WI if access is always permitted.

<!-- -->

Attributes  
CNTACR\<n\> is a 32-bit register.

###### Field descriptions

<div id="ext_cntacr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ea6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ea6" />

</div>

<span id="field_ext_cntacr_fieldset_0_reserved">Bits \[31:6\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_ext_cntacr_fieldset_0_rwpt">RWPT, bit \[5\]</span>  
Read/write access to the EL1 Physical Timer registers <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-11-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue?lang=en#reg_ext_cntp_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-11-CNTP-CVAL--Counter-timer-Physical-Timer-CompareValue?lang=en#reg_ext_cntp_cval">CNTP_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-12-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue?lang=en#reg_ext_cntp_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-12-CNTP-TVAL--Counter-timer-Physical-Timer-TimerValue?lang=en#reg_ext_cntp_tval">CNTP_TVAL</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-10-CNTP-CTL--Counter-timer-Physical-Timer-Control?lang=en#reg_ext_cntp_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-10-CNTP-CTL--Counter-timer-Physical-Timer-Control?lang=en#reg_ext_cntp_ctl">CNTP_CTL</a>, in frame \<n\>.

| **RWPT** | **Meaning**                                                                                                      |
|----------|------------------------------------------------------------------------------------------------------------------|
| `'0'`    | No access to the EL1 Physical Timer registers in frame \<n\>. The registers are <span class="small">RES0</span>. |
| `'1'`    | Read/write access to the EL1 Physical Timer registers in frame \<n\>.                                            |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntacr_fieldset_0_rwvt">RWVT, bit \[4\]</span>  
Read/write access to the Virtual Timer register <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-18-CNTV-CVAL--Counter-timer-Virtual-Timer-CompareValue?lang=en#reg_ext_cntv_cval">CNTV_CVAL</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-19-CNTV-TVAL--Counter-timer-Virtual-Timer-TimerValue?lang=en#reg_ext_cntv_tval">CNTV_TVAL</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-17-CNTV-CTL--Counter-timer-Virtual-Timer-Control?lang=en#reg_ext_cntv_ctl">CNTV_CTL</a>, in frame \<n\>.

| **RWVT** | **Meaning**                                                                                                 |
|----------|-------------------------------------------------------------------------------------------------------------|
| `'0'`    | No access to the Virtual Timer registers in frame \<n\>. The registers are <span class="small">RES0</span>. |
| `'1'`    | Read/write access to the Virtual Timer registers in frame \<n\>.                                            |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntacr_fieldset_0_rvoff">RVOFF, bit \[3\]</span>  
Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a>, in frame \<n\>.

| **RVOFF** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`     | No access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a> in frame \<n\>. The register is <span class="small">RES0</span>. |
| `'1'`     | Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-21-CNTVOFF--Counter-timer-Virtual-Offset?lang=en#reg_ext_cntvoff">CNTVOFF</a> in frame \<n\>.                                           |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntacr_fieldset_0_rfrq">RFRQ, bit \[2\]</span>  
Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a>, in frame \<n\>.

| **RFRQ** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | No access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a> in frame \<n\>. The register is <span class="small">RES0</span>. |
| `'1'`    | Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-7-CNTFRQ--Counter-timer-Frequency?lang=en#reg_ext_cntfrq">CNTFRQ</a> in frame \<n\>.                                           |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntacr_fieldset_0_rvct">RVCT, bit \[1\]</span>  
Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a>, in frame \<n\>.

| **RVCT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | No access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> in frame \<n\>. The register is <span class="small">RES0</span>. |
| `'1'`    | Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-20-CNTVCT--Counter-timer-Virtual-Count?lang=en#reg_ext_cntvct">CNTVCT</a> in frame \<n\>.                                           |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_ext_cntacr_fieldset_0_rpct">RPCT, bit \[0\]</span>  
Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a>, in frame \<n\>.

| **RPCT** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
|----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`    | No access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a> in frame \<n\>. The register is <span class="small">RES0</span>. |
| `'1'`    | Read-only access to <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-13-CNTPCT--Counter-timer-Physical-Count?lang=en#reg_ext_cntpct">CNTPCT</a> in frame \<n\>.                                           |

The reset behavior of this field is:

- On a Timer reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTACR\<n\>

In a system that supports the Realm Management Extension, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a>.NS\<n\> describes how these registers can be accessed by Root or Realm accesses.

In a system that recognizes two Security states:

- CNTACR\<n\> is always accessible by Secure accesses.
- <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-7-Generic-Timer-memory-mapped-register-descriptions/-I5-7-9-CNTNSAR--Counter-timer-Non-secure-Access-Register?lang=en#reg_ext_cntnsar">CNTNSAR</a>.NS\<n\> determines whether CNTACR\<n\> is accessible by Non-secure accesses.

CNTACR\<n\> can be accessed through the memory-mapped interfaces:

| **Component** | **Frame**  | **Offset**         | **Instance** |
|---------------|------------|--------------------|--------------|
| Timer         | CNTCTLBase | `0x040` + (4 \* n) | CNTACR\<n\>  |

Accesses to this register are RW.
