#include <stdio.h>

static double to_meters(double value, char unit) {
    switch (unit) {
        case 'k': return value * 1000.0;
        case 'c': return value / 100.0;
        case 'm': return value;
        default:  return -1.0;
    }
}

static double from_meters(double meters, char unit) {
    switch (unit) {
        case 'k': return meters / 1000.0;
        case 'c': return meters * 100.0;
        case 'm': return meters;
        default:  return -1.0;
    }
}

int main(void) {
    double value;
    char from_unit, to_unit;

    printf("Input the value of distance: ");
    if (scanf("%lf", &value) != 1) {
        fprintf(stderr, "Invalid number.\n");
        return 1;
    }

    printf("Input unit (k=km, m=m, c=cm): ");
    scanf(" %c", &from_unit);

    printf("Target unit (k=km, m=m, c=cm): ");
    scanf(" %c", &to_unit);

    double meters = to_meters(value, from_unit);
    double result = (meters >= 0.0) ? from_meters(meters, to_unit) : -1.0;

    if (result < 0.0) {
        fprintf(stderr, "Unsupported unit.\n");
        return 1;
    }

    printf("%.4f %c = %.4f %c\n", value, from_unit, result, to_unit);
    return 0;
}
