/*
 * To change this license header, choose License Headers in Project Properties.
 * To change this template file, choose Tools | Templates
 * and open the template in the editor.
 */
package com.sjprogramming.restapi.entity;

import java.io.Serializable;
import javax.persistence.Column;
import javax.persistence.Entity;
import javax.persistence.*;
/**
 *
 * @author yassmine el arbi
 */
@Entity
public class student implements Serializable {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column (nullable=false, updatable=false)
    private Long id;
    @Column(name="student_name")
    private String name;
    @Column(name="student_percentage")
    private Float percentage;
    @Column(name="student_branch")
    private String branch;   
    @Column (name="student_email")
    private String email;
    ;
    
    
    
    public student() {
    }

    public student(String name, Float percentage, String branch, String email) {
        this.name = name;
        this.percentage = percentage;
        this.branch = branch;
        this.email = email;

    }

    
    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
    }
    
    public void setName(String name) {
        this.name = name;
    }

    public void setPercentage(float percentage) {
        this.percentage = percentage;
    }

    public void setBranch(String branch) {
        this.branch = branch;
    }
    
    
    public String getName() {
        return name;
    }

    public Float getPercentage() {
        return percentage;
    }

    public String getBranch() {
        return branch;
    }
    
    public String getEmail() {
    return email;
    }

    public void setEmail(String email) {
        this.email = email;
    }


}

