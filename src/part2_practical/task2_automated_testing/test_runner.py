"""
Interactive Test Automation System
"""

import streamlit as st
import time
import pandas as pd
from datetime import datetime
import json

class TestAutomation:
    def __init__(self):
        self.test_scenarios = []
    
    def render_page(self):
        st.title("🧪 Automated Testing Suite")
        st.markdown("Create and run automated tests")
        
        tabs = st.tabs(["Create Tests", "Run Tests", "View Results", "Coverage Report"])
        
        with tabs[0]:
            self.create_tests_tab()
        
        with tabs[1]:
            self.run_tests_tab()
        
        with tabs[2]:
            self.view_results_tab()
        
        with tabs[3]:
            self.coverage_report_tab()
    
    def create_tests_tab(self):
        st.header("Create Test Scenarios")
        
        with st.form("test_form"):
            test_name = st.text_input("Test Name:")
            test_type = st.selectbox("Test Type:", 
                ["Unit Test", "Integration Test", "UI Test", "API Test"])
            
            st.subheader("Test Configuration")
            
            if test_type == "UI Test":
                url = st.text_input("Target URL:", "https://example.com")
                action = st.selectbox("Action:", ["Click", "Input Text", "Verify Element", "Submit Form"])
                element = st.text_input("Element Selector:", "#login-button")
                expected = st.text_input("Expected Result:")
            else:
                function_name = st.text_input("Function to Test:")
                test_input = st.text_area("Test Input (JSON):", '{"input": "value"}')
                expected_output = st.text_area("Expected Output (JSON):", '{"result": "success"}')
            
            submit = st.form_submit_button("Add Test")
            
            if submit:
                test_scenario = {
                    "name": test_name,
                    "type": test_type,
                    "timestamp": datetime.now().isoformat(),
                    "status": "pending"
                }
                
                if test_type == "UI Test":
                    test_scenario.update({
                        "url": url,
                        "action": action,
                        "element": element,
                        "expected": expected
                    })
                else:
                    test_scenario.update({
                        "function": function_name,
                        "input": test_input,
                        "expected": expected_output
                    })
                
                if 'test_scenarios' not in st.session_state:
                    st.session_state.test_scenarios = []
                
                st.session_state.test_scenarios.append(test_scenario)
                st.success(f"✅ Test '{test_name}' added")
    
    def run_tests_tab(self):
        st.header("Execute Tests")
        
        if 'test_scenarios' not in st.session_state or not st.session_state.test_scenarios:
            st.warning("No tests created yet. Create tests in the 'Create Tests' tab.")
            return
        
        # Display available tests
        tests_df = pd.DataFrame(st.session_state.test_scenarios)
        st.dataframe(tests_df[['name', 'type', 'status']])
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("▶️ Run All Tests", type="primary"):
                self.execute_all_tests()
        with col2:
            if st.button("🔄 Run Failed Tests"):
                self.execute_failed_tests()
        with col3:
            if st.button("🗑️ Clear Tests"):
                st.session_state.test_scenarios = []
                st.rerun()
        
        # Test execution progress
        if st.session_state.get('test_running', False):
            self.show_test_progress()
    
    def execute_all_tests(self):
        """Execute all test scenarios"""
        st.session_state.test_running = True
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        results = []
        total_tests = len(st.session_state.test_scenarios)
        
        for i, test in enumerate(st.session_state.test_scenarios):
            status_text.text(f"Running: {test['name']}...")
            
            # Simulate test execution
            result = self.run_single_test(test)
            results.append(result)
            
            # Update test status
            st.session_state.test_scenarios[i]['status'] = result['status']
            st.session_state.test_scenarios[i]['execution_time'] = result['execution_time']
            
            progress_bar.progress((i + 1) / total_tests)
            time.sleep(0.5)  # Simulate execution time
        
        st.session_state.test_running = False
        st.session_state.test_results = results
        
        # Show summary
        passed = sum(1 for r in results if r['status'] == 'PASS')
        failed = sum(1 for r in results if r['status'] == 'FAIL')
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Tests", total_tests)
        with col2:
            st.metric("Passed", passed, delta=f"{passed/total_tests*100:.0f}%")
        with col3:
            st.metric("Failed", failed)
        
        if failed == 0:
            st.success("🎉 All tests passed!")
        else:
            st.warning(f"⚠️ {failed} test(s) failed")
    
    def run_single_test(self, test):
        """Simulate running a single test"""
        import random
        
        # Simulate test execution
        execution_time = random.uniform(0.1, 2.0)
        
        # Simulate pass/fail (80% pass rate)
        passed = random.random() > 0.2
        
        return {
            "name": test['name'],
            "type": test['type'],
            "status": "PASS" if passed else "FAIL",
            "execution_time": execution_time,
            "timestamp": datetime.now().isoformat(),
            "error": None if passed else "Assertion failed: Expected value not found"
        }
    
    def view_results_tab(self):
        st.header("Test Results")
        
        if 'test_results' not in st.session_state:
            st.info("No test results available. Run tests first.")
            return
        
        results_df = pd.DataFrame(st.session_state.test_results)
        
        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Tests", len(results_df))
        with col2:
            passed = len(results_df[results_df['status'] == 'PASS'])
            st.metric("Passed", passed)
        with col3:
            failed = len(results_df[results_df['status'] == 'FAIL'])
            st.metric("Failed", failed)
        with col4:
            avg_time = results_df['execution_time'].mean()
            st.metric("Avg Time", f"{avg_time:.2f}s")
        
        # Results table
        st.subheader("Detailed Results")
        
        # Color code the status
        def color_status(val):
            color = 'green' if val == 'PASS' else 'red'
            return f'color: {color}'
        
        styled_df = results_df.style.applymap(color_status, subset=['status'])
        st.dataframe(styled_df)
        
        # Export options
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📊 Export to CSV"):
                csv = results_df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"test_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
        
        with col2:
            if st.button("📄 Generate Report"):
                report = self.generate_test_report(results_df)
                st.download_button(
                    label="Download Report",
                    data=report,
                    file_name=f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                    mime="text/plain"
                )
    
    def coverage_report_tab(self):
        st.header("Test Coverage Analysis")
        
        # Mock coverage data
        coverage_data = {
            "Module": ["Authentication", "Database", "API", "UI", "Utils"],
            "Lines": [250, 180, 320, 450, 120],
            "Covered": [230, 165, 280, 400, 115],
            "Coverage %": [92, 91.7, 87.5, 88.9, 95.8]
        }
        
        coverage_df = pd.DataFrame(coverage_data)
        
        # Overall coverage
        total_lines = sum(coverage_data["Lines"])
        total_covered = sum(coverage_data["Covered"])
        overall_coverage = (total_covered / total_lines) * 100
        
        st.metric("Overall Test Coverage", f"{overall_coverage:.1f}%")
        
        # Coverage by module
        st.subheader("Coverage by Module")
        
        import plotly.express as px
        fig = px.bar(coverage_df, x="Module", y="Coverage %", 
                     color="Coverage %",
                     color_continuous_scale="RdYlGn",
                     range_color=[0, 100])
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Detailed coverage table
        st.subheader("Detailed Coverage")
        st.dataframe(coverage_df, use_container_width=True)
        
        # Recommendations
        st.subheader("Coverage Recommendations")
        low_coverage = coverage_df[coverage_df["Coverage %"] < 90]
        if not low_coverage.empty:
            st.warning("⚠️ Modules with coverage below 90%:")
            for _, row in low_coverage.iterrows():
                st.write(f"- {row['Module']}: {row['Coverage %']:.1f}%")
        else:
            st.success("✅ All modules have coverage above 90%")
    
    def generate_test_report(self, results_df):
        """Generate a test report"""
        passed = len(results_df[results_df['status'] == 'PASS'])
        failed = len(results_df[results_df['status'] == 'FAIL'])
        total = len(results_df)
        
        report = f"""
AUTOMATED TEST REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

SUMMARY
=======
Total Tests: {total}
Passed: {passed}
Failed: {failed}
Success Rate: {(passed/total*100):.1f}%
Average Execution Time: {results_df['execution_time'].mean():.2f}s

DETAILED RESULTS
================
"""
        for _, row in results_df.iterrows():
            report += f"\nTest: {row['name']}\n"
            report += f"Type: {row['type']}\n"
            report += f"Status: {row['status']}\n"
            report += f"Time: {row['execution_time']:.2f}s\n"
            if row['error']:
                report += f"Error: {row['error']}\n"
            report += "-" * 40
        
        return report

    def execute_failed_tests(self):
        """Re-run only failed tests"""
        failed_tests = [t for t in st.session_state.test_scenarios if t.get('status') == 'FAIL']
        if not failed_tests:
            st.info("No failed tests to re-run")
            return
        
        st.info(f"Re-running {len(failed_tests)} failed tests...")
        # Similar to execute_all_tests but only for failed ones