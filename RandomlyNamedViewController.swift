//
//  RandomlyNamedViewController.swift
//  RandomApp
//
//  Created by Assistant on 2023-10-27.
//

import UIKit

class RandomlyNamedViewController: UIViewController {

    override func viewDidLoad() {
        super.viewDidLoad()
        
        // Set a background color
        self.view.backgroundColor = UIColor.systemBackground
        
        // Add a label
        let label = UILabel()
        label.text = "Hello from RandomlyNamedViewController!"
        label.textAlignment = .center
        label.translatesAutoresizingMaskIntoConstraints = false
        
        self.view.addSubview(label)
        
        // Add constraints for the label
        NSLayoutConstraint.activate([
            label.centerXAnchor.constraint(equalTo: self.view.centerXAnchor),
            label.centerYAnchor.constraint(equalTo: self.view.centerYAnchor)
        ])
    }
    
    override func didReceiveMemoryWarning() {
        super.didReceiveMemoryWarning()
        // Dispose of any resources that can be recreated.
    }
}