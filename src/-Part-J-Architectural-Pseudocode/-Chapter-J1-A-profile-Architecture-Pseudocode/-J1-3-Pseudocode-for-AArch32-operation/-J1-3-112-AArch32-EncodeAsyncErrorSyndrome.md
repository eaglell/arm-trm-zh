##### ​J1.3.112
AArch32_EncodeAsyncErrorSyndrome

##### J1.3.112 AArch32_EncodeAsyncErrorSyndrome

<div>

    // AArch32_EncodeAsyncErrorSyndrome()
    // ==================================
    // Return the encoding for specified  ErrorState for an SError exception taken
    // to AArch32 state.
    func AArch32_EncodeAsyncErrorSyndrome(errorstate : ErrorState) => bits(2)
    begin
        case errorstate of
            when ErrorState_UC  => return ‘00’;
            when ErrorState_UEU => return ‘01’;
            when ErrorState_UEO => return ‘10’;
            when ErrorState_UER => return ‘11’;
            otherwise           => unreachable;
        end;
    end;

</div>
