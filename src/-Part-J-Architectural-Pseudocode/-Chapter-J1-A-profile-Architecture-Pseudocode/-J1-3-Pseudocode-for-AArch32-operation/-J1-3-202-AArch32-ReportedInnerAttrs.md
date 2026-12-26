##### ​J1.3.202
AArch32_ReportedInnerAttrs

##### J1.3.202 AArch32_ReportedInnerAttrs

<div>

    // AArch32_ReportedInnerAttrs()
    // ============================
    // The value returned in this field can be the resulting attribute, as determined by any permitted
    // implementation choices and any applicable configuration bits, instead of the value that appears
    // in the translation table descriptor.
    impdef func AArch32_ReportedInnerAttrs(attrs : bits(3)) => bits(3)
    begin
        return attrs;
    end;

</div>
