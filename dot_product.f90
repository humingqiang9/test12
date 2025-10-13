program test_dot_product
    implicit none
    integer, parameter :: n = 3
    real, dimension(n) :: a = [1.0, 2.0, 3.0]
    real, dimension(n) :: b = [4.0, 5.0, 6.0]
    real :: result

    call dot_product_sub(a, b, n, result)
    print *, 'The dot product is: ', result

end program test_dot_product

subroutine dot_product_sub(vector_a, vector_b, size, dot_product)
    implicit none
    integer, intent(in) :: size
    real, dimension(size), intent(in) :: vector_a, vector_b
    real, intent(out) :: dot_product
    integer :: i

    dot_product = 0.0
    do i = 1, size
        dot_product = dot_product + vector_a(i) * vector_b(i)
    end do
end subroutine dot_product_sub