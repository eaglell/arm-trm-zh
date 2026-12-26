##### ​J1.4.327 FPDecodeRM

##### J1.4.327 FPDecodeRM

<div>

    // FPDecodeRM()
    // ============
    // Decode most common AArch32 floating-point rounding encoding.
    func FPDecodeRM(rm : bits(2)) => FPRounding
    begin
        var result : FPRounding;
        case rm of
            when ‘00’ => result = FPRounding_TIEAWAY; // A
            when ‘01’ => result = FPRounding_TIEEVEN; // N
            when ‘10’ => result = FPRounding_POSINF;  // P
            when ‘11’ => result = FPRounding_NEGINF;  // M
        end;
        return result;
    end;

</div>
