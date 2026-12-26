##### ​J1.2.425
AArch64_EncodeSyncErrorSyndrome

##### J1.2.425 AArch64_EncodeSyncErrorSyndrome

<div>

    // AArch64_EncodeSyncErrorSyndrome()
    // =================================
    // Return the encoding for specified ErrorState for a synchronous Abort
    // exception taken to AArch64 state.
    func AArch64_EncodeSyncErrorSyndrome(errorstate : ErrorState) => bits(2)
    begin
        case errorstate of
            when ErrorState_UC  => return ‘10’;
            when ErrorState_UEU => return ‘10’;    // UEU is reported as UC
            when ErrorState_UEO => return ‘11’;
            when ErrorState_UER => return ‘00’;
            otherwise           => unreachable;
        end;
    end;

</div>
