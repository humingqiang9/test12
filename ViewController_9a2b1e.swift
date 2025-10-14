import UIKit

class MyCustomViewController: UIViewController {

    // MARK: - Lifecycle
    override func viewDidLoad() {
        super.viewDidLoad()
        setupView()
    }

    // MARK: - Private Methods
    private func setupView() {
        view.backgroundColor = .systemBackground
        title = "My Custom View"
    }
}